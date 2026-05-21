import json

with open('meridian_exports/skills_and_workflows.json', 'r') as f:
    data = json.load(f)

assert len(data) == 6, "Should have 6 agents"
assert "engineering-ai-engineer" in data, "AI Engineer missing"
assert "agents-orchestrator" in data, "Orchestrator missing"
assert "Experiment Tracker" in data, "Experiment Tracker missing"

print("All tests passed.")
