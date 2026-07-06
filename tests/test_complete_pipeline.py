import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from agents.orchestrator import AgentOrchestrator

agent = AgentOrchestrator()

print("=" * 60)
print("STARTING SESSION")
print("=" * 60)

result = agent.start_session(
    "john",
    ["Communication", "Leadership"]
)

print(result["question"])

answers = [
    "I led a team during a hackathon.",
    "One teammate wanted a different solution, so I organized a discussion.",
    "I encouraged everyone to explain their ideas before making a decision.",
    "We finally selected the best approach together.",
    "Our project finished successfully and our team learned a lot."
]

for answer in answers:

    print("\nUSER:", answer)

    result = agent.run_next_step(answer)

    print(result)

print("\n")
print("=" * 60)
print("UPLOADING EVIDENCE")
print("=" * 60)

agent.process_evidence_upload(
    "sample_data/resume.txt",
    "txt"
)

print(agent.run_next_step())

print("\n")
print("=" * 60)
print("SCORING")
print("=" * 60)

print(agent.run_next_step())

print("\n")
print("=" * 60)
print("GROWTH")
print("=" * 60)

print(agent.run_next_step())

print("\n")
print("=" * 60)
print("REFLECTION")
print("=" * 60)

print(agent.run_next_step())

print("\n")
print("=" * 60)
print("COMPLETE")
print("=" * 60)

print(agent.run_next_step())