import os
import sys

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.evidence_agent import EvidenceAgent

agent = EvidenceAgent()

result = agent.parse_document(
    "sample_data/resume.txt",
    "txt"
)

print(result)