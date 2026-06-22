import json

with open('meridian_exports/skills_and_workflows.json', 'r') as f:
    data = json.load(f)

md_content = "# Meridian-Gravity Agent Skills and Workflows\n\n"
md_content += "This document contains the consolidated skills and workflows extracted for the Meridian-gravity AI environment.\n\n"

for agent_name, agent_data in data.items():
    md_content += f"## Agent: {agent_name}\n\n"

    md_content += "### Skills & Capabilities\n\n"
    for skill in agent_data['skills']:
        md_content += f"{skill['content']}\n\n"

    md_content += "### Workflow Process\n\n"
    for workflow in agent_data['workflows']:
        md_content += f"{workflow['content']}\n\n"

    md_content += "---\n\n"

with open('meridian_exports/SKILLS_AND_WORKFLOWS.md', 'w') as f:
    f.write(md_content)

print("Generated markdown file: meridian_exports/SKILLS_AND_WORKFLOWS.md")
