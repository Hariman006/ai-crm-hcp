from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import uuid
import traceback

from database import get_db, init_db
from models import Interaction, HCP
from schemas import (
    InteractionCreate,
    InteractionUpdate,
    InteractionResponse,
    ChatMessage,
    ChatResponse,
    HCPCreate,
    HCPResponse
)

# Import agent with error handling
try:
    from agent.graph import run_agent
    AGENT_AVAILABLE = True
except Exception as e:
    print(f"Warning: Agent not available: {e}")
    AGENT_AVAILABLE = False

# Initialize FastAPI app
app = FastAPI(
    title="AI-First CRM HCP API",
    description="Healthcare Professional CRM with AI Agent",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
def startup_event():
    init_db()
    print("✅ Database initialized successfully")
    if AGENT_AVAILABLE:
        print("✅ AI Agent is ready")
    else:
        print("⚠️  AI Agent not available - check GROQ_API_KEY")

# Store conversation history (in production, use Redis or similar)
conversation_store = {}

# Health check endpoint
@app.get("/")
def read_root():
    return {
        "message": "AI-First CRM HCP API",
        "status": "running",
        "version": "1.0.0",
        "agent_available": AGENT_AVAILABLE
    }

# Chat endpoint - Conversational interface
@app.post("/api/chat", response_model=ChatResponse)
async def chat(message: ChatMessage):
    """
    Conversational interface to interact with the AI agent.
    The agent can use any of the 5 tools based on the conversation.
    """
    try:
        # Get or create conversation ID
        conversation_id = message.conversation_id or str(uuid.uuid4())
        
        # Get conversation history
        history = conversation_store.get(conversation_id, [])
        
        if not AGENT_AVAILABLE:
            # Fallback response when agent is not available
            return ChatResponse(
                response="I apologize, but the AI agent is currently not configured. Please ensure GROQ_API_KEY is set in your .env file. You can still use the Form Mode to log interactions.",
                conversation_id=conversation_id
            )
        
        # Run the agent
        try:
            response = run_agent(message.message, history)
        except Exception as agent_error:
            print(f"Agent error: {agent_error}")
            print(traceback.format_exc())
            response = f"I encountered an error: {str(agent_error)}. Please check if your GROQ_API_KEY is valid."
        
        # Update conversation history
        from langchain_core.messages import HumanMessage, AIMessage
        history.append(HumanMessage(content=message.message))
        history.append(AIMessage(content=response))
        conversation_store[conversation_id] = history
        
        return ChatResponse(
            response=response,
            conversation_id=conversation_id
        )
    except Exception as e:
        print(f"Chat error: {e}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

# Create interaction (Form-based)
@app.post("/api/interactions", response_model=InteractionResponse)
def create_interaction(interaction: InteractionCreate, db: Session = Depends(get_db)):
    """
    Create a new interaction using structured form data.
    """
    try:
        # Check if HCP exists
        hcp = db.query(HCP).filter(HCP.id == interaction.hcp_id).first()
        if not hcp:
            # Create HCP if doesn't exist
            hcp = HCP(
                id=interaction.hcp_id,
                name=interaction.hcp_name
            )
            db.add(hcp)
            db.commit()
        
        # Create interaction
        db_interaction = Interaction(
            hcp_id=interaction.hcp_id,
            hcp_name=interaction.hcp_name,
            interaction_date=interaction.interaction_date,
            interaction_type=interaction.interaction_type,
            products_discussed=interaction.products_discussed,
            notes=interaction.notes,
            created_by=interaction.created_by
        )
        
        db.add(db_interaction)
        db.commit()
        db.refresh(db_interaction)
        
        return db_interaction
    except Exception as e:
        db.rollback()
        print(f"Error creating interaction: {e}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Error creating interaction: {str(e)}")

# Get all interactions
@app.get("/api/interactions", response_model=List[InteractionResponse])
def get_interactions(
    skip: int = 0,
    limit: int = 100,
    hcp_name: str = None,
    db: Session = Depends(get_db)
):
    """
    Retrieve all interactions with optional filtering.
    """
    query = db.query(Interaction)
    
    if hcp_name:
        query = query.filter(Interaction.hcp_name.ilike(f"%{hcp_name}%"))
    
    interactions = query.order_by(Interaction.interaction_date.desc()).offset(skip).limit(limit).all()
    return interactions

# Get single interaction
@app.get("/api/interactions/{interaction_id}", response_model=InteractionResponse)
def get_interaction(interaction_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific interaction by ID.
    """
    interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    if not interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    return interaction

# Update interaction
@app.put("/api/interactions/{interaction_id}", response_model=InteractionResponse)
def update_interaction(
    interaction_id: int,
    interaction_update: InteractionUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing interaction.
    """
    db_interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    
    if not db_interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    # Update fields
    update_data = interaction_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_interaction, field, value)
    
    db.commit()
    db.refresh(db_interaction)
    
    return db_interaction

# Delete interaction
@app.delete("/api/interactions/{interaction_id}")
def delete_interaction(interaction_id: int, db: Session = Depends(get_db)):
    """
    Delete an interaction.
    """
    db_interaction = db.query(Interaction).filter(Interaction.id == interaction_id).first()
    
    if not db_interaction:
        raise HTTPException(status_code=404, detail="Interaction not found")
    
    db.delete(db_interaction)
    db.commit()
    
    return {"message": "Interaction deleted successfully"}

# HCP endpoints
@app.post("/api/hcps", response_model=HCPResponse)
def create_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    """
    Create a new HCP profile.
    """
    db_hcp = HCP(**hcp.dict())
    db.add(db_hcp)
    db.commit()
    db.refresh(db_hcp)
    return db_hcp

@app.get("/api/hcps", response_model=List[HCPResponse])
def get_hcps(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Retrieve all HCPs.
    """
    hcps = db.query(HCP).offset(skip).limit(limit).all()
    return hcps

@app.get("/api/hcps/{hcp_id}", response_model=HCPResponse)
def get_hcp(hcp_id: int, db: Session = Depends(get_db)):
    """
    Retrieve a specific HCP by ID.
    """
    hcp = db.query(HCP).filter(HCP.id == hcp_id).first()
    if not hcp:
        raise HTTPException(status_code=404, detail="HCP not found")
    return hcp

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)