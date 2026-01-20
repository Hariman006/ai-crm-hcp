# Quick Start Guide

Getting this running is pretty straightforward. Here's what you need to do.

## What You'll Need

- Python 3.9 or newer
- Node.js 16 or newer
- A Groq API key (free from https://console.groq.com/keys)

That's it! No PostgreSQL or MySQL needed - we're using SQLite which just works out of the box.

## Setup Steps

### 1. Get Your Groq API Key

Head to https://console.groq.com/keys and sign up (it's free). Create an API key and copy it - you'll need it in a minute.

### 2. Backend Setup

Open your terminal and run these commands:

```bash
cd backend

# Set up Python virtual environment
python -m venv venv

# Activate it (choose based on your OS)
source venv/bin/activate          # Mac/Linux
venv\Scripts\activate             # Windows

# Install the packages
pip install -r requirements.txt

# Set up your API key
cp .env.example .env
```

Now open the `.env` file and add your Groq API key:

```env
GROQ_API_KEY=gsk_your_actual_key_here
DATABASE_URL=sqlite:///./crm_hcp.db
```

Start the backend:

```bash
python -m uvicorn main:app --reload
```

You should see it running at http://localhost:8000

### 3. Frontend Setup

Open a new terminal window:

```bash
cd frontend

# Install packages
npm install

# Start it up
npm start
```

The app should open automatically in your browser at http://localhost:3000

## Try It Out

### Form Mode Test

1. You'll see a toggle at the top - make sure "Form Mode" is selected
2. Fill in some test data:
   - HCP ID: 1
   - HCP Name: Dr. John Smith
   - Pick today's date
   - Interaction Type: Visit
   - Products: Product A, Product B
   - Notes: "Discussed new medication, doctor was interested"
3. Click "Log Interaction"

You should see it appear in the list below.

### Chat Mode Test

1. Click the "Chat Mode" toggle
2. Try typing: "Log my visit with Dr. Sarah Johnson today where we talked about diabetes treatment"
3. The AI should process it and create the interaction
4. Try some other commands:
   - "Show me all my interactions"
   - "Get Dr. Smith's profile"
   - "Update interaction 1 to add follow-up needed"

If the chat responds, everything's working!

## Making Your Video

You need a 10-15 minute video showing everything works. Here's a simple structure:

**First 3-4 minutes: Show the app working**
- Toggle between form and chat modes
- Log an interaction using the form
- Log an interaction using chat
- Show the interactions list

**Next 5-6 minutes: Demonstrate the 5 tools**

Use the chat to show each tool:
1. Log interaction: "Log visit with Dr. Garcia"
2. Search: "Show all visits this week"
3. Get profile: "Get Dr. Garcia's profile"
4. Edit: "Update interaction 1 to say follow-up needed"
5. Summary: "Summarize interaction 1"

**Next 3-4 minutes: Walk through the code**
- Open VSCode or your editor
- Show `backend/agent/graph.py` - explain how LangGraph works
- Show `backend/agent/tools.py` - show the 5 tools
- Briefly show how the frontend connects to backend

**Last 2-3 minutes: Talk about what you learned**
- What was interesting about LangGraph
- Any challenges you ran into
- What you'd do differently next time

Keep it conversational - you're explaining your work, not reading a script.

## Common Issues

**Backend won't start:**
- Make sure you activated the virtual environment
- Check your .env file has the GROQ_API_KEY
- Try `pip install -r requirements.txt` again

**Frontend won't start:**
- Delete the `node_modules` folder and run `npm install` again
- Make sure the backend is running first
- Check if something else is using port 3000

**Chat not working:**
- Verify your GROQ_API_KEY is correct in .env
- Restart the backend after changing .env
- Check the backend terminal for error messages
- Make sure you replaced graph.py with the updated version (using llama-3.3-70b-versatile)

**Model error:**
If you see an error about gemma2-9b-it being decommissioned, you need to update `backend/agent/graph.py` to use `llama-3.3-70b-versatile` instead. The updated file should already have this change.

## Uploading to GitHub

Since you're doing manual upload:

1. Clean up your project first:
   - Delete the `backend/venv` folder
   - Delete the `frontend/node_modules` folder
   - Delete any `__pycache__` folders
   - Delete `backend/.env` (keep .env.example though)
   - Delete `backend/crm_hcp.db`

2. Go to https://github.com/new and create a new repository
   - Name it something like `ai-crm-hcp`
   - Make it public
   - Don't check any initialization boxes

3. On the new repo page, click "uploading an existing file"

4. Drag all your project files into the upload area

5. Add a commit message like:
   ```
   Initial commit - AI-powered HCP CRM with LangGraph
   
   Built with FastAPI, React, and LangGraph. Uses Groq's 
   llama-3.3-70b-versatile model for natural language 
   interaction logging.
   ```

6. Click "Commit changes"

Your repository URL will be something like:
```
https://github.com/your-username/ai-crm-hcp
```

## Final Checks

Before you submit:

- Both backend and frontend run without errors
- Form mode works - can create interactions
- Chat mode works - AI responds and creates interactions
- All 5 tools can be demonstrated via chat
- Video is recorded (10-15 minutes, MP4 or MOV)
- Code is on GitHub
- README.md looks good on GitHub
- No .env file in the repository (only .env.example)

## Recording Tips

- Test your microphone first
- Close unnecessary browser tabs
- Do a practice run before the real recording
- If you mess up, just keep going - it shows you're human
- Speak naturally, like you're explaining to a colleague
- Show your face at least partially (requirement)

## Submission

You'll need:
1. Your GitHub repository URL
2. Your video file

Submit both at: https://forms.gle/MjmRRBcobokiszCfA

---

That's it! The hardest part is already done - you've built everything. Now just show it off and explain what you learned.

Good luck!
