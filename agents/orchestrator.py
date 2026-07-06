"""
Orchestrator Module for Human Skills Guardian AI.

The orchestrator coordinates states, manages control flow between the different 
agents (Interview, Evidence, Scoring, Growth, Reflection), and holds session states. 
It represents the central entry point for running a complete skill evaluation workflow.
"""

from typing import Dict, Any, List
from agents.interview_agent import InterviewAgent
from agents.evidence_agent import EvidenceAgent
from agents.scoring_agent import ScoringAgent
from agents.growth_agent import GrowthAgent
from agents.reflection_agent import ReflectionAgent
from memory.memory import MemoryModule

class AgentOrchestrator:
    """
    Coordinates interactions, data flow, and transitions between specialized agents.
    """
    def __init__(self, config: Dict[str, Any] = None):
        """
        Initializes the Orchestrator with all specialized sub-agents.
        """
        self.config = config or {}

        self.interview_agent = InterviewAgent()
        self.evidence_agent = EvidenceAgent()
        self.scoring_agent = ScoringAgent()
        self.growth_agent = GrowthAgent()
        self.reflection_agent = ReflectionAgent()

        self.memory = MemoryModule()

        # Session state
        self.session_id = None
        self.user_id = None
        self.skills = [
            "Communication",
            "Leadership",
            "Teamwork",
            "Problem Solving",
            "Critical Thinking",
            "Decision Making",
            "Adaptability",
            "Emotional Intelligence",
            "Creativity",
            "Strategic Thinking",
            "Planning",
            "Time Management",
            "Curiosity",
            "Learning Agility",
            "Storytelling"
        ]
        self.evidence_digest = {}
        self.current_step = "interview"
        self.max_questions = 5
        self.question_count = 0

    def start_session(self, user_id: str, skills_to_assess: List[str]) -> Dict[str, Any]:
        """
        Starts a new assessment session.
        """

        self.user_id = user_id
        self.session_id = f"{user_id}_session"
        self.skills = skills_to_assess


        history = self.memory.get_session_history(self.session_id)

        first_question = self.interview_agent.generate_next_question(history)

        self.memory.save_message(
            self.session_id,
            "assistant",
            first_question
        )

        return {
            "success": True,
            "session_id": self.session_id,
            "question": first_question,
            "skills": self.skills
        }

    def process_evidence_upload(
        self,
        file_path: str,
        file_type: str
    ) ->Dict[str, Any]:
        """
        Sends uploaded documents to the Evidence Agent.
        """

        self.evidence_digest = self.evidence_agent.parse_document(
            file_path,
            file_type
        )


        return self.evidence_digest

    def run_next_step(self, user_input: str = None) -> Dict[str, Any]:
        """
        Controls the workflow between all agents.
        """

        # ---------------- INTERVIEW ---------------- #

        if self.current_step == "interview":

            # Save the user's response only if one exists
            if user_input is not None:

                self.memory.save_message(
                    self.session_id,
                    "user",
                    user_input
                )

                self.question_count += 1

            history = self.memory.get_session_history(self.session_id)

            if len(history) == 0:

                question = self.interview_agent.generate_next_question([])

                self.memory.save_message(
                    self.session_id,
                    "assistant",
                    question
                )

                return {
                    "stage": "interview",
                    "question": question
                }

            # Continue interview
            if self.question_count < self.max_questions:

                if len(history) == 0:
                    question = self.interview_agent.generate_next_question([])
                else:
                    question = self.interview_agent.generate_next_question(history)

                self.memory.save_message(
                    self.session_id,
                    "assistant",
                    question
                    )

                return {
                    "stage": "interview",
                    "question": question
                }

            # Interview finished
            self.current_step = "evidence"

            return {
                "stage": "evidence",
                "message": "Interview completed."
            }

        # Placeholder stages
        elif self.current_step == "evidence":

            transcript = self.memory.get_session_history(
                self.session_id
            )

            evidence = self.evidence_agent.extract_from_transcript(
                transcript
            )

            self.evidence_digest = evidence

            self.current_step = "scoring"

            return {
                "stage": "evidence",
                "evidence": evidence
            }

        elif self.current_step == "scoring":

            transcript = self.memory.get_session_history(
            self.session_id
            )

            score_report = self.scoring_agent.score_all_skills(
                self.skills,
                transcript,
                self.evidence_digest
            )

            self.scores = {
                score.skill: score.model_dump()
                for score in score_report.scores
            }

            self.score_report = score_report

            self.current_step = "growth"

            return {
                "stage": "scoring",
                "scores": score_report
            }

        elif self.current_step == "growth":

            growth = self.growth_agent.generate_growth_plan(
                self.scores
            )

            self.growth_plan = growth

            self.current_step = "reflection"

            return {
                "stage": "growth",
                "growth": growth
            }

        elif self.current_step == "reflection":

            transcript = self.memory.get_session_history(
                self.session_id
            )

            audit = self.reflection_agent.audit_assessment(
                transcript,
                self.evidence_digest,
                self.scores
            )

            self.audit = audit

            self.current_step = "complete"

            return {
                "stage": "reflection",
                "audit": audit
            }

        return {
            "stage": "complete"
        }
