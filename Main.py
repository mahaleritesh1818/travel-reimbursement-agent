import json
from agent import TravelReimbursementAgent

with open("claims.json", "r") as f:
    claim = json.load(f)

agent = TravelReimbursementAgent()

result = agent.process_claim(claim)

print(result)