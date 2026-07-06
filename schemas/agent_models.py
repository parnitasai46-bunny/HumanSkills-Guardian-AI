from typing import List
from pydantic import BaseModel


class SkillEvidence(BaseModel):
    skill: str
    evidence: List[str]
    confidence: str


class EvidenceOutput(BaseModel):
    skills: List[SkillEvidence]
    summary: str


class SkillScore(BaseModel):
    skill: str
    score: int
    confidence: str
    justification: str
    improvement: str
class ScoreReport(BaseModel):
    scores: List[SkillScore]

    overall_strengths: List[str]
    overall_weaknesses: List[str]
    overall_summary: str


class GrowthPlan(BaseModel):
    strengths: List[str]
    weaknesses: List[str]
    plan_30_days: List[str]
    plan_90_days: List[str]
    resources: List[str]
    practice_exercises: List[str] = []


class AuditReport(BaseModel):
    approved: bool
    issues: List[str]
    recommendations: List[str]
    confidence: str