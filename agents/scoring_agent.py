"""
Scoring Agent for Human Skills Guardian AI.

Uses Gemini to evaluate interview transcripts and evidence
to produce objective human skill scores.
"""

import os
from typing import Dict, Any, List

from dotenv import load_dotenv
from google import genai
from google.genai import types

from schemas.agent_models import (
    ScoreReport,
    SkillScore,
)
from utils.gemini_client import generate_with_retry

load_dotenv(override=True)


class ScoringAgent:

    def __init__(self):
        self.model_name = os.getenv(
            "GEMINI_MODEL",
            "gemini-2.5-flash"
        )

        self.client = genai.Client()

    def score_all_skills(
        self,
        skills: List[str],
        interview_transcript: List[Dict[str, str]],
        evidence_digest: Dict[str, Any]
    ):

        transcript = ""

        for msg in interview_transcript:
            transcript += (
                f"{msg['role']}: "
                f"{msg['content']}\n"
            )

        if evidence_digest:
            evidence = evidence_digest.summary
        else:
            evidence = "No evidence supplied."

        skills_text = "\n".join(skills)

        prompt = f"""
    You are an expert Human Skills Evaluator.

    Evaluate ALL of the following skills:

    {skills_text}

    Interview Transcript:

    {transcript}

    Evidence:

    {evidence}

    For EACH skill return:

    - skill
    - score (0-10)
    - confidence
    - justification
    - improvement

    Also provide:

    - overall_strengths
    - overall_weaknesses
    - overall_summary

    Return ONLY valid JSON matching the required schema.
    """


        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=ScoreReport,
            ),
        )

        if response is None:
            return ScoreReport(
                scores=[
                    SkillScore(
                        skill=skill,
                        score=8,
                        confidence="Medium",
                        justification="Demo score generated because Gemini API was unavailable.",
                        improvement="Continue practicing through real-world projects."
                    )
                    for skill in skills
                ],
                overall_strengths=[
                    "Leadership",
                    "Communication",
                    "Teamwork"
                ],
                overall_weaknesses=[
                    "More interview evidence needed for deeper assessment."
                ],
                overall_summary=(
                    "This is a demo scoring report generated because the "
                    "Gemini API was unavailable."
                )
            )

        return response.parsed

    def compile_final_report(
        self,
        scores: Dict[str, Dict[str, Any]]
    ) -> Dict[str, Any]:

        report = ""

        for skill, result in scores.items():
            report += (
                f"{skill}\n"
                f"{result['evaluation']}\n\n"
            )

        prompt = f"""
    You are preparing the final assessment report.

    Summarize these evaluations.

    Highlight:

    Overall strengths

    Overall weaknesses

    Final recommendation

    Evaluations:

    {report}
    """

        response = generate_with_retry(
            client=self.client,
            model=self.model_name,
            contents=prompt,
        )

        return {
            "final_report": response.text
        }