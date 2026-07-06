import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from agents.orchestrator import AgentOrchestrator

orc = AgentOrchestrator()

start = orc.start_session(
    "john",
    ["Communication", "Leadership"]
)

print("\nFIRST QUESTION\n")
print(start["question"])

for i in range(5):

    print(f"\nUSER ANSWER {i+1}")

    result = orc.run_next_step(
        "I led a hackathon team and resolved several conflicts."
    )

    print(result)