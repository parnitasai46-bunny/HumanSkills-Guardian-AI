"""
Evidence Agent Module for Human Skills Guardian AI.

This agent analyzes uploaded documents and extracts evidence of human skills
using the Gemini API.
"""

import os
from typing import Dict, Any, List

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas.agent_models import EvidenceOutput
from utils.gemini_client import generate_with_retry

load_dotenv(override=True)


class EvidenceAgent:

    def __init__(self):
        self.model_name = os.getenv(
            "GEMINI_MODEL", 
            "gemini-2.5-flash"
        )
        self.client = genai.Client()

    def parse_document(self, file_path: str, file_type: str) -> Dict[str, Any]:
        """
        Reads a document and asks Gemini to extract evidence of human skills.
        """

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                document_text = f.read()

        except Exception:
            return {
                "success": False,
                "error": "Unable to analyze the uploaded document."
            }

        prompt = f"""
You are the Evidence Verification Agent.

Analyze the following document.

Extract evidence related to:

- Communication
- Leadership
- Teamwork
- Problem Solving
- Critical Thinking
- Decision Making
- Adaptability
- Emotional Intelligence
- Creativity
- Strategic Thinking
- Planning
- Time Management
- Curiosity
- Learning Agility
- Storytelling

For each skill provide:

1. Evidence found
2. Confidence (Low/Medium/High)

Finally provide a short summary.

Document:

{document_text}
"""

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=EvidenceOutput,
            ),
        )

        # Demo Mode fallback
        if response is None:
            return EvidenceOutput(
                skills=[
                    {
                        "skill": "Leadership",
                        "evidence": [
                            "Led a hackathon team.",
                            "Mentored junior students."
                        ],
                        "confidence": "High",
                    },
                    {
                        "skill": "Communication",
                        "evidence": [
                            "Presented project results."
                        ],
                        "confidence": "Medium",
                    },
                    {
                        "skill": "Teamwork",
                        "evidence": [
                    "       Worked collaboratively on projects."
                        ],
                        "confidence": "High",
                    },
                ],
                summary=(
                    "Demo evidence generated because the Gemini API "
                    "was unavailable."
                ),
            )

        return response.parsed
    
    def extract_from_transcript(
        self,
        transcript: list
    ):
        """
        Extract evidence directly from interview conversation.
        """

        conversation = ""

        for msg in transcript:

            role = msg["role"].capitalize()

            conversation += f"{role}: {msg['content']}\n\n"

        prompt = f"""
    You are the Evidence Verification Agent.

    Below is an interview transcript.

    Extract evidence of the following skills:

    - Communication
    - Leadership
    - Teamwork
    - Critical Thinking
    - Problem Solving
    - Adaptability
    - Emotional Intelligence

    For each skill provide:

    1. Evidence found
    2. Confidence

    Finally provide a concise summary.

    Interview:

    {conversation}
    """

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=EvidenceOutput,
            ),
        )

        if response is None:

            return EvidenceOutput(
                skills=[],
                summary="Demo evidence."
            )

        return response.parsed

    def synthesize_evidence(
        self,
        parsed_evidences: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        combined = ""

        for evidence in parsed_evidences:
            if evidence.get("success"):
                combined += evidence["summary"] + "\n\n"

        if not combined.strip():
            return {
                "success": False,
                "summary": "No evidence available."
            }

        prompt = f"""
You are an AI Evidence Synthesizer.

Merge the following evidence into one concise report.

Highlight:

• strongest skills

• weakest skills

• recurring themes

Evidence:

{combined}
"""

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
        )

        if response is None:
            return {
                "success": True,
                "summary": (
                    "Demo synthesized evidence. "
                    "Strong leadership, teamwork and communication."
                )
            }

        return {
            "success": True,
            "summary": response.text
        }