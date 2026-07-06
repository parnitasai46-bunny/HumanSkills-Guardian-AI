import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from agents.orchestrator import AgentOrchestrator

orchestrator = AgentOrchestrator()

result = orchestrator.start_session(
    user_id="john",
    skills_to_assess=[
        "Communication",
        "Leadership"
    ]
)

print(result)