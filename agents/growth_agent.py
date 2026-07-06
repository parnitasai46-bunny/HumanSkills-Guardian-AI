"""
Growth Agent for Human Skills Guardian AI.

Generates personalized improvement plans
based on assessment scores.
"""

import os
from typing import Dict, Any

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas.agent_models import GrowthPlan
from utils.gemini_client import generate_with_retry

load_dotenv(override=True)


class GrowthAgent:

    def __init__(self):
        self.model_name = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

        self.client = genai.Client()

    def generate_growth_plan(
        self,
        skill_scores: Dict[str, Dict[str, Any]],
        user_goals: str = None
    ) -> Dict[str, Any]:

        scores = ""

        for skill, result in skill_scores.items():

            scores += f"""
        Skill:
        {result["skill"]}

        Score:
        {result["score"]}/10

        Confidence:
        {result["confidence"]}

        Justification:
        {result["justification"]}

        Suggested Improvement:
        {result["improvement"]}

        """

        prompt = f"""
You are an expert career coach.

Based on these skill evaluations, create
a personalized growth roadmap.

User Goal:

{user_goals or "Become a better professional."}

Evaluations:

{scores}

Return ONLY structured JSON matching the required schema.
"""

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=GrowthPlan,
            ),
        )

        # Demo Mode
        if response is None:

            return GrowthPlan(
                strengths=[
                    "Leadership",
                    "Communication"
                ],
                weaknesses=[
                    "Critical Thinking",
                    "Decision Making"
                ],
                plan_30_days=[
                    "Practice mock interviews.",
                    "Take part in weekly team discussions."
                ],
                plan_90_days=[
                    "Lead a real-world project.",
                    "Mentor junior students."
                ],
                resources=[
                    "Coursera Leadership",
                    "Google Project Management"
                ],
                practice_exercises=[
                    "Lead one group discussion every week."
                ]
            )

        return response.parsed

    def design_practice_exercise(
        self,
        skill_name: str,
        target_level: int
    ):

        prompt = f"""
Design one realistic practice exercise
to improve

Skill:
{skill_name}

Target Level:
{target_level}/10

Return:

Title

Scenario

Instructions

Success Criteria
"""

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
        )

        if response is None:
            return {
                "exercise":
                "Lead a small team project and conduct a retrospective meeting afterwards."
            }

        return {
            "exercise": response.text
        }