@echo off
echo ================================================
echo Fixing LangGraph Dependencies - Complete Reset
echo ================================================
echo.

echo Step 1: Uninstalling ALL langchain packages...
pip uninstall -y langgraph langchain langchain-groq langchain-core langchain-community langchain-text-splitters

echo.
echo Step 2: Clearing pip cache...
pip cache purge

echo.
echo Step 3: Installing packages in correct order...
pip install langchain-core==0.1.52
pip install langchain==0.1.20
pip install langchain-community==0.0.38
pip install langchain-groq==0.1.3
pip install langgraph==0.0.55

echo.
echo Step 4: Verifying installation...
pip list | findstr langchain
pip list | findstr langgraph

echo.
echo ================================================
echo Fix Complete!
echo ================================================
echo.
echo Now try running: python -m uvicorn main:app --reload
pause
