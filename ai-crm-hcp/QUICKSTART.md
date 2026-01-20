# 🚀 Quick Start Guide

Follow these steps to get the AI-First CRM HCP Module running quickly.

## ⚡ Prerequisites Checklist

- [ ] Python 3.10+ installed
- [ ] Node.js 16+ installed
- [ ] PostgreSQL or MySQL installed
- [ ] Groq API key (get from https://console.groq.com/keys)

## 📋 Step-by-Step Setup

### Step 1: Get Groq API Key

1. Go to https://console.groq.com/keys
2. Sign up or log in
3. Create a new API key
4. Copy the key (you'll need it in Step 3)

### Step 2: Set Up Database

**For PostgreSQL:**
```bash
createdb crm_hcp_db
```

**For MySQL:**
```bash
mysql -u root -p
CREATE DATABASE crm_hcp_db;
exit;
```

### Step 3: Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On Mac/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your keys
# Use nano, vim, or any text editor
nano .env
```

**Edit .env file:**
```env
GROQ_API_KEY=your_actual_groq_api_key_here
DATABASE_URL=postgresql://user:password@localhost:5432/crm_hcp_db
```

**Start the backend:**
```bash
uvicorn main:app --reload
```

✅ Backend should be running at http://localhost:8000

### Step 4: Frontend Setup

Open a new terminal:

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

✅ Frontend should open automatically at http://localhost:3000

## 🎯 Testing the Application

### Test 1: Form Mode
1. Make sure you're on http://localhost:3000
2. Click "Form Mode" toggle (should be selected by default)
3. Fill in:
   - HCP ID: 1
   - HCP Name: Dr. John Smith
   - Interaction Date: Today's date
   - Interaction Type: Visit
   - Products Discussed: Product X, Product Y
   - Notes: "Discussed new cardiac medication. Dr. Smith showed interest."
4. Click "Log Interaction"
5. You should see success message and the interaction appear below

### Test 2: Chat Mode
1. Click "Chat Mode" toggle
2. Type: "Log my visit with Dr. Sarah Johnson today about diabetes treatment"
3. Press Send
4. The AI should respond and create the interaction
5. Try: "Search for interactions with Dr. Smith"
6. Try: "Get profile for Dr. Johnson"

### Test 3: Verify Backend Tools

Open http://localhost:8000/docs to see FastAPI documentation and test endpoints directly.

## 🎥 Creating Your Video

### Recording Checklist

- [ ] Show frontend at http://localhost:3000
- [ ] Demonstrate Form Mode (create interaction)
- [ ] Demonstrate Chat Mode (natural language)
- [ ] Show all 5 tools working:
  - [ ] log_interaction_tool (via chat: "Log visit with Dr. X")
  - [ ] search_interactions_tool (via chat: "Show all interactions")
  - [ ] get_hcp_profile_tool (via chat: "Get profile for Dr. X")
  - [ ] edit_interaction_tool (via chat: "Update interaction 1")
  - [ ] generate_summary_tool (via chat: "Generate summary for interaction 1")
- [ ] Explain code architecture
- [ ] Share personal understanding

### Video Structure (10-15 minutes)

**Minute 1-3: Frontend Demo**
- Show both modes
- Create interaction in form
- Create interaction in chat

**Minute 4-8: Tools Demo**
- Demonstrate each of the 5 tools
- Show the responses
- Explain what each tool does

**Minute 9-12: Code Walkthrough**
- Show backend/agent/graph.py
- Show backend/agent/tools.py
- Explain LangGraph flow
- Show Redux setup

**Minute 13-15: Personal Understanding**
- What you learned
- Challenges faced
- Key insights

## 🐛 Troubleshooting

### Backend won't start
- Check if port 8000 is already in use
- Verify Python version: `python --version`
- Check .env file exists and has correct values
- Verify database is running

### Frontend won't start
- Check if port 3000 is already in use
- Verify Node.js version: `node --version`
- Try: `rm -rf node_modules && npm install`

### Database connection error
- Verify database is running
- Check DATABASE_URL in .env
- Ensure database exists: `psql -l` or `mysql -u root -p`

### Chat not responding
- Check GROQ_API_KEY in .env
- Verify backend is running at http://localhost:8000
- Check browser console for errors

## 📤 GitHub Submission

```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "AI-First CRM HCP Module with LangGraph"

# Create GitHub repository (via GitHub website)
# Then connect and push:
git remote add origin https://github.com/yourusername/ai-crm-hcp.git
git branch -M main
git push -u origin main
```

## 🎬 Recording Your Video

**Recommended Tools:**
- **Mac:** QuickTime Player or OBS Studio
- **Windows:** OBS Studio or Xbox Game Bar
- **Linux:** OBS Studio or SimpleScreenRecorder

**Settings:**
- Resolution: 1080p
- Format: MP4 or MOV
- Audio: Clear (test before full recording)
- Camera: Visible throughout

## ✅ Final Checklist

Before submitting:

- [ ] README.md is comprehensive
- [ ] All 5 tools are implemented
- [ ] Both form and chat modes work
- [ ] Video is 10-15 minutes
- [ ] Code is pushed to GitHub
- [ ] .env.example is included (not .env)
- [ ] Requirements.txt is complete
- [ ] Database schema is documented

## 🎓 Good Luck!

You've got this! The project is well-structured and follows all requirements.

**Remember:**
- LangGraph is the key component
- All 5 tools must be demonstrated
- Video should show understanding, not just functionality
- Clean, well-documented code matters

---

**Need Help?**
- LangGraph Docs: https://langchain-ai.github.io/langgraph/
- FastAPI Docs: https://fastapi.tiangolo.com/
- React Redux: https://react-redux.js.org/
