# AI-First CRM for Healthcare Professionals

A conversational AI-powered CRM system built for healthcare sales representatives to manage their interactions with doctors and medical professionals. This project uses LangGraph and Groq's LLM to create an intelligent agent that can log, search, and analyze HCP interactions through natural conversation.

## What This Does

Sales reps can log their doctor visits and calls in two ways:
1. **Traditional Form** - Fill out structured fields like any normal CRM
2. **AI Chat** - Just tell the AI what happened in plain English and it figures out the rest

The AI agent has 5 specialized tools it can use to help manage interactions, search records, and generate insights.

## Tech Stack

**Frontend:**
- React 18 with Redux for state management
- Clean UI with Google Inter font
- Switches between form and chat modes

**Backend:**
- Python FastAPI for the API
- SQLite database (easy setup, no server needed)
- LangGraph for the AI agent architecture
- Groq API with llama-3.3-70b-versatile model

**Why These Choices:**
- SQLite instead of PostgreSQL/MySQL because it's simpler and doesn't require installing a database server
- llama-3.3-70b-versatile model because the originally planned gemma2-9b-it was decommissioned, and this one actually works better anyway
- LangGraph gives us fine control over how the AI decides which tools to use

## The 5 LangGraph Tools

The AI agent has access to these tools and decides when to use them based on what you ask:

### 1. log_interaction_tool (Required)
Logs new interactions with healthcare professionals. The AI extracts the doctor's name, what you discussed, products mentioned, and the date from your natural language description. If the doctor isn't in the system yet, it creates their profile automatically.

**Example:** "I visited Dr. Smith this morning and talked about our new diabetes medication"

### 2. edit_interaction_tool (Required)
Updates existing interaction records. You can modify notes, change the interaction type, update products discussed, or mark if follow-up is needed.

**Example:** "Update interaction 5 to say follow-up is needed next week"

### 3. search_interactions_tool
Searches through past interactions using filters like doctor name, date range, or interaction type. Returns results sorted by most recent first.

**Example:** "Show me all my phone calls with Dr. Johnson from last month"

### 4. get_hcp_profile_tool
Pulls up complete information about a healthcare professional including their contact details, specialty, and history of interactions with them.

**Example:** "Get me Dr. Williams' profile"

### 5. generate_summary_tool
Creates an AI-generated summary of an interaction and analyzes the sentiment (positive, neutral, or negative) based on the notes.

**Example:** "Summarize interaction 10"

## How the LangGraph Agent Works

The agent uses a StateGraph that flows like this:

```
You send a message → Agent reads it → Decides if it needs tools → Calls the right tool → Returns response
                         ↑                                                              |
                         └──────────────────────────────────────────────────────────────┘
```

The agent maintains conversation context, so you can have back-and-forth discussions about interactions without repeating yourself. It decides which tool to use based on what you're asking for.

## Project Structure

```
ai-crm-hcp/
├── backend/
│   ├── agent/
│   │   ├── graph.py          # LangGraph agent setup
│   │   └── tools.py          # The 5 tools
│   ├── database.py           # SQLite config
│   ├── models.py             # Database tables
│   ├── schemas.py            # Data validation
│   ├── main.py               # FastAPI app
│   └── requirements.txt      # Python packages
│
└── frontend/
    ├── src/
    │   ├── components/       # React components
    │   └── redux/           # State management
    └── package.json         # Node packages
```

## Getting Started

### What You Need
- Python 3.9 or higher
- Node.js 16 or higher  
- A Groq API key (free at https://console.groq.com/keys)

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt

# Set up your API key
cp .env.example .env
# Edit .env and add your GROQ_API_KEY

# Run it
python -m uvicorn main:app --reload
```

The API will be at http://localhost:8000

### Frontend Setup

```bash
cd frontend

# Install packages
npm install

# Start it
npm start
```

The app will open at http://localhost:3000

## Using the App

### Form Mode
Click on Form Mode, fill in the fields (doctor name, date, what happened, etc), and submit. Pretty straightforward.

### Chat Mode
Click on Chat Mode and just talk to the AI naturally:

- "Log my visit with Dr. Garcia today where we discussed the new hypertension medication"
- "Show me all my interactions from this week"
- "What's Dr. Martinez's profile?"
- "Update interaction 3 to add that I need to follow up"
- "Summarize what happened in interaction 7"

The AI figures out what you want and uses the right tool to do it.

## API Endpoints

If you want to use the API directly:

**Chat:**
- POST /api/chat - Talk to the AI agent

**Interactions:**
- POST /api/interactions - Create new interaction
- GET /api/interactions - Get all interactions  
- GET /api/interactions/{id} - Get one interaction
- PUT /api/interactions/{id} - Update interaction
- DELETE /api/interactions/{id} - Delete interaction

**HCP Profiles:**
- POST /api/hcps - Create doctor profile
- GET /api/hcps - Get all doctors
- GET /api/hcps/{id} - Get one doctor

## Database Schema

**HCPs Table:**
Stores doctor information - name, specialty, hospital, contact details

**Interactions Table:**
Stores every interaction - which doctor, when, what type (visit/call/email/conference), products discussed, your notes, AI-generated summary, sentiment analysis, whether follow-up is needed

The products_discussed field stores a JSON array so you can list multiple products per interaction.

## What I Learned Building This

**LangGraph is really powerful** for controlling AI agent behavior. You define the flow explicitly instead of hoping the AI does the right thing.

**Tool-based architecture** makes it easy to add new capabilities. Each tool is independent and focused on one task.

**The model switch** from gemma2-9b-it to llama-3.3-70b-versatile was actually beneficial - the newer model handles tool calls more reliably and gives better responses.

**Redux state management** keeps the frontend predictable and makes debugging way easier.

**SQLite** was the right choice for this project - no database server to set up, just works out of the box.

## Challenges I Dealt With

- Getting LangGraph to work with different versions of langchain packages (dependency hell is real)
- Making the agent reliably extract entities from natural language descriptions
- Handling conversation context across multiple turns
- Making sure the chat UI updates in real-time without lag

## Security Notes

Don't commit your .env file (it has your API key). The .env.example shows what variables you need without exposing actual values. In production, you'd want to add proper authentication, rate limiting, and input validation.

## Future Ideas

Some things that would make this better:
- User authentication so multiple reps can use it
- Analytics dashboard showing trends in HCP interactions
- Email reminders for follow-ups
- Export interactions to Excel or PDF for reports
- Voice-to-text so you can log interactions while driving

## Testing the Tools

There's a test_tools.py script you can run to verify all 5 tools work:

```bash
python test_tools.py
```

It'll test each tool with sample data and show you the results.

## Resources

- LangGraph docs: https://langchain-ai.github.io/langgraph/
- Groq API docs: https://console.groq.com/docs  
- FastAPI docs: https://fastapi.tiangolo.com/

---
