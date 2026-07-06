"""
Local Test Suite for InterviewAgent.

This test instantiates the InterviewAgent, initiates a new interview session 
with an empty history, prints the first question, simulates a user response, 
and generates the next adaptive follow-up question.
"""

import sys
import os

# Ensure the project root directory is in the Python path so we can import the agents
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from agents.interview_agent import InterviewAgent

# Load environment variables from the .env file (override any existing process env variables)
load_dotenv(override=True)

def run_local_test():
    print("--------------------------------------------------")
    print("Starting Local InterviewAgent Test")
    print("--------------------------------------------------")
    
    # 1. Instantiate the InterviewAgent
    # The agent will load prompts/interview_prompt.txt automatically.
    print("[1/4] Instantiating InterviewAgent...")
    agent = InterviewAgent()
    print("      InterviewAgent initialized successfully.")

    # 2. Start with an empty conversation history
    print("\n[2/4] Initializing empty conversation history...")
    conversation_history = []

    # 3. Print the first interview question
    print("      Generating first interview question...")
    first_question = agent.generate_next_question(conversation_history)
    print(f"\nINTERVIEWER QUESTION 1:\n{first_question}\n")

    # 4. Simulate one user response
    # We add the interviewer's first question to history
    conversation_history.append({"role": "assistant", "content": first_question})
    
    simulated_response = (
        "In my last project, I noticed our team was struggling to align on the technical stack. "
        "Instead of forcing a decision, I set up a whiteboard session where everyone could map out "
        "the pros and cons of each approach. This helped us reach a consensus collaboratively."
    )
    print(f"SIMULATED USER RESPONSE:\n{simulated_response}\n")
    
    # Add user response to history
    conversation_history.append({"role": "user", "content": simulated_response})

    # 5. Generate a second adaptive follow-up question
    print("[3/4] Generating second adaptive follow-up question...")
    second_question = agent.generate_next_question(conversation_history)
    print(f"\nINTERVIEWER QUESTION 2 (Follow-up):\n{second_question}\n")
    
    print("--------------------------------------------------")
    print("Test Completed Successfully!")
    print("--------------------------------------------------")

if __name__ == "__main__":
    # Check if API Key is configured before running the test to output a helpful notice
    if not os.getenv("GEMINI_API_KEY"):
        print("[WARNING] GEMINI_API_KEY is not set in the environment or .env file.")
        print("Please copy .env.example to .env and configure your GEMINI_API_KEY before running this test.\n")
    
    try:
        run_local_test()
    except Exception as e:
        print(f"\nTest failed with error: {e}")
