"""
Human Skills Guardian AI - Main CLI Entry Point.

This script initializes configuration variables, loads environment variables, 
and provides a CLI interface to start assessment workflows directly from the command line.
"""

import os
import argparse
from dotenv import load_dotenv
from agents.orchestrator import AgentOrchestrator

def main():
    # Load environment variables from .env
    load_dotenv()
    
    parser = argparse.ArgumentParser(
        description="Human Skills Guardian AI - CLI Interface"
    )
    parser.add_argument(
        "--skills", 
        nargs="+", 
        default=["Communication", "Critical Thinking"],
        help="List of human skills to assess (separated by spaces)."
    )
    parser.add_argument(
        "--evidence", 
        type=str, 
        help="Path to file or folder containing documents to analyze before interview."
    )
    
    args = parser.parse_args()

    print("======================================================================")
    print("🛡️  Welcome to Human Skills Guardian AI (Kaggle Capstone) 🛡️")
    print("======================================================================\n")
    
    # 1. Check for API key presence
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[WARNING] GEMINI_API_KEY not found in environment.")
        print("Please copy .env.example to .env and configure your Google AI Studio API key.")
        print("Continuing in mock-mode if initialized...\n")
    
    # 2. Instantiate Orchestrator
    config = {
        "model_name": os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        "max_turns": int(os.getenv("MAX_INTERVIEW_TURNS", 10)),
    }
    orchestrator = AgentOrchestrator(config=config)
    
    print(f"Target Skills for Assessment: {', '.join(args.skills)}")
    if args.evidence:
        print(f"Evidence source path: {args.evidence}")
        # TODO: call orchestrator.process_evidence_upload(args.evidence)

    print("\nStarting Assessment Session...")
    # TODO: Connect main loops and execute CLI interaction

if __name__ == "__main__":
    main()
