# AI-First CRM HCP Module - Log Interaction Screen

An AI-powered Customer Relationship Management (CRM) system designed specifically for Healthcare Professional (HCP) interactions using LangGraph and Groq LLM.

## 🎯 Project Overview

This application provides field representatives with a flexible way to log interactions with Healthcare Professionals through either:
- **Structured Form Interface** - Traditional form-based data entry
- **Conversational Chat Interface** - Natural language interaction with AI agent

## 🏗️ Architecture

### Tech Stack

**Frontend:**
- React 18
- Redux Toolkit for state management
- Axios for API calls
- Google Inter font

**Backend:**
- Python 3.10+
- FastAPI
- SQLAlchemy ORM
- PostgreSQL/MySQL database

**AI Framework:**
- LangGraph for agent orchestration
- Groq API with `gemma2-9b-it` model
- 5 specialized tools for HCP management

## 🤖 LangGraph AI Agent

### Agent Architecture

The LangGraph agent uses a **StateGraph** to manage conversation flow and tool execution:

```
User Input → Agent Node → Tool Selection → Tool Execution → Response
                ↑                                              |
                └──────────────────────────────────────────────┘
```

### 5 LangGraph Tools

#### 1. **log_interaction_tool** ✅ (REQUIRED)
- **Purpose:** Capture new HCP interactions
- **Features:**
  - Extracts entities from natural language
  - Automatically creates HCP records if needed
  - Parses dates and products
  - Stores structured interaction data
- **Example:** "Log my visit with Dr. Smith today about Product X"

#### 2. **edit_interaction_tool** ✅ (REQUIRED)
- **Purpose:** Modify existing interaction records
- **Features:**
  - Update notes, type, products
  - Set follow-up requirements
  - Maintain audit trail
- **Example:** "Update interaction 123 to add follow-up needed"

#### 3. **search_interactions_tool**
- **Purpose:** Search and filter past interactions
- **Features:**
  - Filter by HCP name, date range, type
  - Partial text matching
  - Sorted by most recent
- **Example:** "Show me all calls with Dr. Johnson this month"

#### 4. **get_hcp_profile_tool**
- **Purpose:** Retrieve detailed HCP information
- **Features:**
  - Complete profile data
  - Interaction history summary
  - Contact information
- **Example:** "Get profile for Dr. Sarah Williams"

#### 5. **generate_summary_tool**
- **Purpose:** AI-powered interaction summarization
- **Features:**
  - Automatic summary generation
  - Sentiment analysis (Positive/Neutral/Negative)
  - Key points extraction
- **Example:** "Generate summary for interaction 456"

### How LangGraph Works in This Project

1. **State Management:** Uses `AgentState` TypedDict to track messages and actions
2. **Tool Binding:** Tools are bound to Groq's LLM for intelligent selection
3. **Conditional Routing:** Decides whether to continue with tools or end conversation
4. **Conversation History:** Maintains context across multiple turns

## 📁 Project Structure

```
ai-crm-hcp/
├── backend/
│   ├── agent/
│   │   ├── __init__.py
│   │   ├── graph.py          # LangGraph agent implementation
│   │   └── tools.py          # 5 LangGraph tools
│   ├── database.py           # SQLAlchemy setup
│   ├── models.py             # Database models
│   ├── schemas.py            # Pydantic schemas
│   ├── main.py               # FastAPI application
│   ├── requirements.txt
│   └── .env.example
│
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/
    │   │   ├── LogInteractionScreen.js
    │   │   ├── FormMode.js
    │   │   ├── ChatMode.js
    │   │   ├── ToggleSwitch.js
    │   │   └── InteractionList.js
    │   ├── redux/
    │   │   ├── store.js
    │   │   └── slices/
    │   │       └── interactionSlice.js
    │   ├── App.js
    │   └── index.js
    └── package.json
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10 or higher
- Node.js 16 or higher
- PostgreSQL or MySQL
- Groq API key (https://console.groq.com/keys)

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
```

Edit `.env` file:
```env
GROQ_API_KEY=your_groq_api_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/crm_hcp_db
```

5. **Create database:**
```bash
# PostgreSQL
createdb crm_hcp_db

# Or MySQL
mysql -u root -p -e "CREATE DATABASE crm_hcp_db;"
```

6. **Run the backend:**
```bash
uvicorn main:app --reload
```

Backend will run at: http://localhost:8000

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Start the development server:**
```bash
npm start
```

Frontend will run at: http://localhost:3000

## 📡 API Endpoints

### Interactions

- `POST /api/chat` - Conversational AI interface
- `POST /api/interactions` - Create interaction (form)
- `GET /api/interactions` - List all interactions
- `GET /api/interactions/{id}` - Get specific interaction
- `PUT /api/interactions/{id}` - Update interaction
- `DELETE /api/interactions/{id}` - Delete interaction

### HCPs

- `POST /api/hcps` - Create HCP profile
- `GET /api/hcps` - List all HCPs
- `GET /api/hcps/{id}` - Get specific HCP

## 💡 Usage Examples

### Form Mode

1. Toggle to "Form Mode"
2. Enter HCP details:
   - HCP ID and Name
   - Interaction date and type
   - Products discussed
   - Detailed notes
3. Click "Log Interaction"

### Chat Mode

1. Toggle to "Chat Mode"
2. Type natural language requests:
   - "Log my visit with Dr. Smith today"
   - "I met Dr. Johnson and discussed Product X"
   - "Search for all interactions this week"
   - "Get profile for Dr. Williams"
   - "Generate summary for interaction 123"

## 🔧 Database Schema

### HCPs Table
```sql
- id (Primary Key)
- name
- specialty
- hospital
- email
- phone
- address
- created_at
- updated_at
```

### Interactions Table
```sql
- id (Primary Key)
- hcp_id (Foreign Key)
- hcp_name
- interaction_date
- interaction_type (Visit/Call/Email/Conference)
- products_discussed (JSON Array)
- notes
- summary (AI-generated)
- sentiment (Positive/Neutral/Negative)
- follow_up_required
- follow_up_date
- created_by
- created_at
- updated_at
```

## 🎨 Features

✅ **Dual Interface:** Form and Chat modes
✅ **AI-Powered:** LangGraph agent with 5 specialized tools
✅ **Smart Entity Extraction:** Automatic parsing of names, dates, products
✅ **Sentiment Analysis:** Automatic sentiment detection
✅ **Real-time Updates:** Redux state management
✅ **Responsive Design:** Works on desktop and mobile
✅ **Google Inter Font:** Professional typography

## 🧪 Testing the Tools

### Test Scenario 1: Log Interaction via Chat
```
User: "I visited Dr. John Smith today and discussed our new cardiac medication"
Agent: [Uses log_interaction_tool]
Result: New interaction created
```

### Test Scenario 2: Search Interactions
```
User: "Show me all visits from last week"
Agent: [Uses search_interactions_tool]
Result: Filtered list of interactions
```

### Test Scenario 3: Get HCP Profile
```
User: "Get profile for Dr. Smith"
Agent: [Uses get_hcp_profile_tool]
Result: Complete HCP profile with history
```

### Test Scenario 4: Edit Interaction
```
User: "Update interaction 5 to mark follow-up needed"
Agent: [Uses edit_interaction_tool]
Result: Interaction updated
```

### Test Scenario 5: Generate Summary
```
User: "Generate summary for interaction 3"
Agent: [Uses generate_summary_tool]
Result: AI summary with sentiment
```

## 🎥 Video Demonstration

The video walkthrough covers:
1. Frontend URL demonstration
2. All 5 LangGraph tools in action
3. Code flow and architecture explanation
4. Personal understanding and insights

## 🔐 Security Notes

- Never commit `.env` files
- Use environment variables for sensitive data
- Implement proper authentication in production
- Validate all user inputs
- Use HTTPS in production

## 🚧 Future Enhancements

- User authentication and authorization
- Advanced analytics dashboard
- Email notifications for follow-ups
- Export interactions to PDF/Excel
- Multi-language support
- Voice-to-text interaction logging

## 📝 License

This project is for educational and evaluation purposes.

## 👨‍💻 Developer Notes

**Key Learnings:**
1. LangGraph provides excellent control over agent behavior
2. Tool-based architecture allows for modular functionality
3. Groq's gemma2-9b-it model is fast and efficient
4. Redux makes state management predictable
5. Dual interface increases user flexibility

**Challenges Overcome:**
- Integrating LangGraph with FastAPI
- Managing conversation state
- Entity extraction from natural language
- Real-time UI updates

## 📞 Support

For questions or issues, please refer to:
- LangGraph Documentation: https://langchain-ai.github.io/langgraph/
- Groq API Docs: https://console.groq.com/docs
- FastAPI Docs: https://fastapi.tiangolo.com/

---

**Built with ❤️ for Round 1 Assignment**
