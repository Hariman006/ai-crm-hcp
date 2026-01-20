"""
Test script to verify all 5 LangGraph tools are working correctly.
Run this after setting up the backend to ensure everything works.
"""

import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:8000/api"

def print_response(title, response):
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")
    print(json.dumps(response, indent=2))
    print()

def test_chat_endpoint(message):
    """Test the chat endpoint with a message"""
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": message}
    )
    return response.json()

def main():
    print("\n🚀 Starting LangGraph Tools Test Suite\n")
    
    # Test 1: log_interaction_tool
    print("📝 Test 1: log_interaction_tool")
    response = test_chat_endpoint(
        "Log my visit with Dr. Emily Wilson today. We discussed our new diabetes medication and she showed great interest."
    )
    print_response("Log Interaction Tool Test", response)
    
    # Test 2: search_interactions_tool
    print("🔍 Test 2: search_interactions_tool")
    response = test_chat_endpoint(
        "Search for all interactions with Dr. Wilson"
    )
    print_response("Search Interactions Tool Test", response)
    
    # Test 3: get_hcp_profile_tool
    print("👤 Test 3: get_hcp_profile_tool")
    response = test_chat_endpoint(
        "Get the profile for Dr. Emily Wilson"
    )
    print_response("Get HCP Profile Tool Test", response)
    
    # Test 4: edit_interaction_tool
    print("✏️ Test 4: edit_interaction_tool")
    response = test_chat_endpoint(
        "Update interaction 1 to add a note that follow-up is required next week"
    )
    print_response("Edit Interaction Tool Test", response)
    
    # Test 5: generate_summary_tool
    print("📊 Test 5: generate_summary_tool")
    response = test_chat_endpoint(
        "Generate a summary for interaction 1"
    )
    print_response("Generate Summary Tool Test", response)
    
    print("\n✅ All 5 tools have been tested!")
    print("\nNote: Check the responses above to verify each tool executed correctly.")
    print("Each response should show the tool being used and returning data.\n")

if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to backend.")
        print("Make sure the backend is running at http://localhost:8000")
        print("Run: cd backend && uvicorn main:app --reload\n")
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}\n")
