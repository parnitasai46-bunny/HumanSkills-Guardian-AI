"""
Interview Agent Module for Human Skills Guardian AI.

This agent is responsible for conducting a natural, empathetic, and open-ended 
behavioral interview to assess human skills. It communicates with the Gemini 
2.5 Flash model, uses system instructions to enforce guidelines, and returns 
only the next question based on the conversation history.
"""

import os
from typing import List, Dict, Any
from dotenv import load_dotenv
from google import genai
from google.genai import types

from utils.gemini_client import generate_with_retry
# Load environment variables from the .env file (override any existing process env variables)
load_dotenv(override=True)

class InterviewAgent:
    """
    Manages the conversational interview process using Gemini 2.5 Flash.
    """
    def __init__(self, system_prompt_path: str = "prompts/interview_prompt.txt"):
        """
        Initializes the Interview Agent, loads system prompt guidelines, and sets up 
        the Gemini Client.

        Args:
            system_prompt_path (str): Path to the system instruction text file.
        """
        self.model_name = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )
        
        # Load the system prompt from the specified file path
        self.system_prompt = self._load_system_prompt(system_prompt_path)
        
        # Initialize the GenAI Client. 
        # By default, genai.Client() automatically reads the GEMINI_API_KEY environment variable.
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

    def _load_system_prompt(self, path: str) -> str:
        """
        Helper method to read the system instructions from a file.
        If the file does not exist, it falls back to a robust default prompt.

        Args:
            path (str): The file path to load the prompt from.

        Returns:
            str: The system instructions string.
        """
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as file:
                    return file.read().strip()
            except Exception as e:
                print(f"[Warning] Failed to read prompt file: {e}. Using default system prompt.")
        
        # Fallback system prompt if prompts/interview_prompt.txt is not found
        return (
            "You are the Interview Agent for Human Skills Guardian AI.\n"
            "Your sole responsibility is to conduct a natural, empathetic, and professional behavioral interview to assess essential human skills (such as communication, empathy, critical thinking, leadership, and collaboration).\n\n"
            "Strict Guidelines:\n"
            "1. Ask only ONE question at a time.\n"
            "2. Ask open-ended behavioral questions. These questions should prompt the user to describe specific past experiences (e.g., 'Tell me about a time when...', 'How did you handle...').\n"
            "3. NEVER ask yes/no questions.\n"
            "4. NEVER score the user.\n"
            "5. NEVER analyze the answer in your response.\n"
            "6. NEVER generate reports or summaries.\n"
            "7. Return ONLY the next interview question.\n"
            "8. Use the previous conversation history to ask adaptive, context-aware follow-up questions that delve deeper into the user's behaviors, decisions, and learning outcomes in their past experiences."
        )

    def generate_next_question(self, conversation_history: List[Dict[str, str]]) -> str:
        """
        Generates the next behavioral interview question based on the conversation history.

        Args:
            conversation_history (list): A list of dictionaries representing the chat history.
                                         Each dictionary must have 'role' (either 'user' or 'assistant'/'model')
                                         and 'content' (the text content of the message).

        Returns:
            str: The next single open-ended interview question.
        """
        # Convert user's conversation history format to Gemini SDK Content types.
        # Gemini expects roles to be either 'user' or 'model'.
        contents = []
        for message in conversation_history:
            role = "user" if message.get("role") == "user" else "model"
            contents.append(
                types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=message.get("content", ""))]
                )
            )

        # If there is no previous conversation history, we prompt the model to initiate the interview.
        if not contents:
            initial_prompt = (
                "Introduce yourself as the Human Skills Guardian AI Interviewer and "
                "ask the first open-ended behavioral question to assess a vital human skill."
            )
            contents.append(
                types.Content(
                    role="user",
                    parts=[types.Part.from_text(text=initial_prompt)]
                )
            )

        # Configure the request to use our system instructions
        config = types.GenerateContentConfig(
            system_instruction=self.system_prompt,
            temperature=0.7, # Moderate temperature to ensure natural but professional variations
        )

        try:

            response = generate_with_retry(
                client=self.client,
                model=self.model_name,
                contents=contents,
            )

            # Demo Mode fallback
            if response is None:
                return (
                    "Tell me about a time when you worked with a team to solve "
                    "a difficult problem. What role did you play and what did "
                    "you learn from the experience?"
                )

            return response.text.strip() if response.text else "Could you elaborate on that?"

        except Exception:
            return(
                "I'm currently unable to generate the next interview "
                "question. Please try again in a few moments."
    
            )
