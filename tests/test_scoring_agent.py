import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agents.scoring_agent import ScoringAgent

agent = ScoringAgent()

transcript = [
    {
        "role": "assistant",
        "content": "Tell me about a time you led a team."
    },
    {
        "role": "user",
        "content": "I led a hackathon team of five students."
    }
]

evidence = {
    "summary":
    "The resume shows leadership, mentoring and teamwork."
}

result = agent.score_skill(
    "Leadership",
    transcript,
    evidence
)

print(result)