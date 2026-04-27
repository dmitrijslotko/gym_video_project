# Hook: Spec Sync Reminder

**Trigger**: After an agent session ends
**Action**: Ask the agent to review changes and check for spec drift
**Prompt**: "Review the changes made in this session. If any source files in src/ were modified, check whether the corresponding spec in .ai/specs/ still accurately reflects the implementation. If there is drift, summarize what changed and suggest spec updates."
