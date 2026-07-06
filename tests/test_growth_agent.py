import os
import sys

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from agents.growth_agent import GrowthAgent

agent = GrowthAgent()

scores = {
    "Leadership": {
        "evaluation":
        """
Leadership Score: 3/10

Needs better communication, delegation and conflict resolution.
"""
    },
    "Communication": {
        "evaluation":
        """
Score: 7/10

Confidence: High

Good communication but can improve storytelling.
"""
    }
}

result = agent.generate_growth_plan(scores)


print(result.model_dump())