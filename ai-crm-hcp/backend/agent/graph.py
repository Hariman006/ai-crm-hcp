from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from .tools import all_tools
import os
from dotenv import load_dotenv
import json

load_dotenv()

# Define the state
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

# Initialize the LLM with Groq - UPDATED MODEL
def create_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not found in environment variables")
    
    # Using llama-3.3-70b-versatile (current, active model)
    llm = ChatGroq(
        api_key=api_key,
        model="llama-3.3-70b-versatile",  # Updated model
        temperature=0.7,
        max_tokens=1024
    )
    return llm

# Bind tools to LLM
def get_llm_with_tools():
    llm = create_llm()
    # Use bind_tools method for newer versions
    try:
        return llm.bind_tools(all_tools)
    except:
        # Fallback for compatibility
        return llm

# Define the agent node
def agent_node(state: AgentState):
    """
    The main agent node that processes messages and decides on tool usage.
    """
    llm_with_tools = get_llm_with_tools()
    
    # Get the messages from state
    messages = state["messages"]
    
    # Call the LLM
    try:
        response = llm_with_tools.invoke(messages)
    except Exception as e:
        print(f"Error invoking LLM: {e}")
        response = AIMessage(content="I apologize, I encountered an error processing your request.")
    
    return {"messages": [response]}

# Define the tool execution node
def tool_node(state: AgentState):
    """
    Execute the tools called by the agent.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    # Get tool calls from the last message
    tool_calls = []
    if hasattr(last_message, "tool_calls"):
        tool_calls = last_message.tool_calls
    elif hasattr(last_message, "additional_kwargs") and "tool_calls" in last_message.additional_kwargs:
        tool_calls = last_message.additional_kwargs["tool_calls"]
    
    tool_messages = []
    for tool_call in tool_calls:
        try:
            # Handle different tool_call formats
            if isinstance(tool_call, dict):
                tool_name = tool_call.get("name") or tool_call.get("function", {}).get("name")
                tool_args = tool_call.get("args") or json.loads(tool_call.get("function", {}).get("arguments", "{}"))
                tool_id = tool_call.get("id", "unknown")
            else:
                tool_name = tool_call.name if hasattr(tool_call, 'name') else str(tool_call)
                tool_args = tool_call.args if hasattr(tool_call, 'args') else {}
                tool_id = tool_call.id if hasattr(tool_call, 'id') else "unknown"
            
            # Execute the tool
            tool = next((t for t in all_tools if t.name == tool_name), None)
            if tool:
                result = tool.invoke(tool_args)
                tool_messages.append(
                    ToolMessage(
                        content=str(result),
                        tool_call_id=tool_id
                    )
                )
        except Exception as e:
            print(f"Error executing tool: {e}")
            tool_messages.append(
                ToolMessage(
                    content=f"Error executing tool: {str(e)}",
                    tool_call_id=tool_id if 'tool_id' in locals() else "error"
                )
            )
    
    return {"messages": tool_messages}

# Define routing logic
def should_continue(state: AgentState):
    """
    Determine whether to continue to tools or end.
    """
    messages = state["messages"]
    last_message = messages[-1]
    
    # Check for tool calls in multiple formats
    has_tool_calls = False
    
    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        has_tool_calls = True
    elif hasattr(last_message, "additional_kwargs"):
        if "tool_calls" in last_message.additional_kwargs and last_message.additional_kwargs["tool_calls"]:
            has_tool_calls = True
    
    return "continue" if has_tool_calls else "end"

# Create the graph
def create_agent_graph():
    """
    Create and compile the LangGraph agent.
    """
    # Initialize the graph
    workflow = StateGraph(AgentState)
    
    # Add nodes
    workflow.add_node("agent", agent_node)
    workflow.add_node("tools", tool_node)
    
    # Set the entry point
    workflow.set_entry_point("agent")
    
    # Add conditional edges
    workflow.add_conditional_edges(
        "agent",
        should_continue,
        {
            "continue": "tools",
            "end": END
        }
    )
    
    # Add edge from tools back to agent
    workflow.add_edge("tools", "agent")
    
    # Compile the graph
    app = workflow.compile()
    
    return app

# System prompt for the agent
SYSTEM_PROMPT = """You are an AI assistant for a Healthcare Professional (HCP) CRM system. 
Your role is to help sales representatives manage their interactions with healthcare professionals.

You have access to the following tools:
1. log_interaction_tool - Log new interactions with HCPs
2. edit_interaction_tool - Edit existing interaction records
3. search_interactions_tool - Search for past interactions
4. get_hcp_profile_tool - Get detailed HCP information
5. generate_summary_tool - Generate AI summaries of interactions

When users ask you to log interactions, extract the relevant information from their message:
- HCP name
- Type of interaction (Visit, Call, Email, Conference)
- Notes about what was discussed
- Products discussed (if any)
- Date (if not mentioned, use today)

Be conversational and helpful. If information is missing, ask for it.
Always confirm actions after using tools.
"""

# Helper function to run the agent
def run_agent(user_message: str, conversation_history: list = None):
    """
    Run the agent with a user message.
    
    Args:
        user_message: The user's input message
        conversation_history: Previous conversation messages
    
    Returns:
        Response from the agent
    """
    try:
        app = create_agent_graph()
        
        # Build message list
        messages = []
        
        # Add system message
        messages.append(HumanMessage(content=SYSTEM_PROMPT))
        
        # Add conversation history if provided
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current user message
        messages.append(HumanMessage(content=user_message))
        
        # Run the graph
        result = app.invoke({
            "messages": messages
        })
        
        # Extract the final response
        final_messages = result["messages"]
        
        # Get the last AI message
        ai_responses = [msg for msg in final_messages if isinstance(msg, AIMessage)]
        
        if ai_responses:
            response = ai_responses[-1].content
            return response if response else "I processed your request."
        else:
            return "I apologize, I couldn't process that request."
    
    except Exception as e:
        print(f"Error in run_agent: {e}")
        return f"I apologize, I encountered an error: {str(e)}"