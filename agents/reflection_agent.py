"""
Reflection Agent for Human Skills Guardian AI.

Reviews the assessment produced by the
other agents and checks for possible
bias, missing evidence and inconsistencies.
"""

import os
from typing import Dict, Any, List

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas.agent_models import AuditReport
from utils.gemini_client import generate_with_retry

load_dotenv(override=True)


class ReflectionAgent:

    def __init__(self):

        self.model_name = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

        self.client = genai.Client()

    def audit_assessment(
        self,
        transcript: List[Dict[str, str]],
        evidence_digest: Dict[str, Any],
        proposed_scores: Dict[str, Any]
    ) -> Dict[str, Any]:

        conversation = ""

        for msg in transcript:

            conversation += (
                f"{msg['role']}: "
                f"{msg['content']}\n"
            )

        if evidence_digest:
            evidence = evidence_digest.summary
        else:
            evidence = "No evidence available."

        scores = ""

        for skill, result in proposed_scores.items():

            scores += f"""
        Skill:
        {skill}

        Score:
        {result["score"]}/10

        Confidence:
        {result["confidence"]}

        Justification:
        {result["justification"]}

        Improvement:
        {result["improvement"]}

        """

        prompt = f"""
You are an independent AI Quality Auditor.

Your job is NOT to score the user.

Your job is to review whether the
assessment itself is fair.

Conversation:

{conversation}

Evidence:

{evidence}

Scores:

{scores}

Check for:

1. Missing evidence

2. Possible bias

3. Unsupported conclusions

4. Confidence level

5. Whether another interview question
would improve the assessment.

Finally return:

Overall Verdict

Issues Found

Suggested Improvements

Confidence in Assessment
"""

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=AuditReport,
            ),
        )

        if response is None:
            return AuditReport(
                approved=True,
                issues=[
                    "Demo Mode: Gemini API unavailable."
                ],
                recommendations=[
                    "Run the assessment again using the live Gemini API."
                ],
                confidence="Medium"
            )

        return response.parsed

    def evaluate_system_performance(
        self,
        interaction_logs: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        logs = ""

        for item in interaction_logs:
            logs += str(item)

        prompt = f"""
You are reviewing an AI multi-agent system.

Interaction Logs:

{logs}

Suggest improvements for:

Interview Agent

Evidence Agent

Scoring Agent

Growth Agent

Overall workflow

Return practical recommendations only.
"""

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )

        return {
            "system_review": response.text
        }