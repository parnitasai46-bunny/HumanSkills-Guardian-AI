import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agents.reflection_agent import ReflectionAgent

agent = ReflectionAgent()

transcript = [
    {
        "role": "assistant",
        "content": "Tell me about a time you led a team."
    },
    {
        "role": "user",
        "content": "I led five students during a hackathon."
    }
]

evidence = {
    "summary":
    "Resume confirms leadership and mentoring experience."
}

scores = {
    "Leadership": {
        "evaluation":
        """
Score: 3/10

Confidence: Low

Needs more behavioural evidence.
"""
    }
}

result = agent.audit_assessment(
    transcript,
    evidence,
    scores
)

print(result.model_dump())