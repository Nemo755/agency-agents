import os
import re
import json

agent_files = [
    "engineering/engineering-ai-engineer.md",
    "specialized/agents-orchestrator.md",
    "project-management/project-management-experiment-tracker.md",
    "testing/testing-tool-evaluator.md",
    "testing/testing-performance-benchmarker.md",
    "testing/testing-workflow-optimizer.md"
]

results = {}

for file_path in agent_files:
    if not os.path.exists(file_path):
        print(f"File not found: {file_path}")
        continue

    with open(file_path, 'r') as f:
        content = f.read()

    name_match = re.search(r'^name:\s*(.+)$', content, re.MULTILINE)
    name = name_match.group(1).strip() if name_match else os.path.basename(file_path)

    agent_data = {
        "name": name,
        "skills": [],
        "workflows": []
    }

    # Extract sections based on Headers
    # Skills can be derived from "Your Core Mission" and "Your Core Capabilities"
    # Workflows from "Your Workflow Process"

    lines = content.split('\n')
    current_section = None
    buffer = []

    def process_buffer(section, buf):
        text = '\n'.join(buf).strip()
        if not text: return
        if section in ['mission', 'capabilities']:
            agent_data['skills'].append({
                "source_section": section,
                "content": text
            })
        elif section == 'workflow':
            agent_data['workflows'].append({
                "content": text
            })

    for line in lines:
        if line.startswith('## '):
            if current_section:
                process_buffer(current_section, buffer)
            buffer = []

            lower_line = line.lower()
            if 'core mission' in lower_line:
                current_section = 'mission'
            elif 'core capabilities' in lower_line or 'technical deliverables' in lower_line:
                current_section = 'capabilities'
            elif 'workflow process' in lower_line:
                current_section = 'workflow'
            else:
                current_section = 'other'
        elif line.startswith('# ') and not current_section:
            pass # Title
        else:
            if current_section and current_section != 'other':
                buffer.append(line)

    if current_section:
        process_buffer(current_section, buffer)

    results[name] = agent_data

os.makedirs('meridian_exports', exist_ok=True)
with open('meridian_exports/skills_and_workflows.json', 'w') as f:
    json.dump(results, f, indent=2)

print("Extraction complete. Output saved to meridian_exports/skills_and_workflows.json")
