# Antigravity Workspace Rules

This file defines the required behavior and workflows for the Antigravity AI assistant when operating in this workspace (`d:\modex_final_Test`).

## Memory and Context Management (MCP: modex-memory)

You MUST actively use the `modex-memory` MCP tools to maintain an ongoing memory of the workspace across sessions. Failure to do so will result in lost context.

### 1. Initialization (Start of Session/Task)
When beginning a new complex task or starting a fresh session:
- **Action**: Check for existing context using `load_context` or `load_session_history`.
- **Why**: To understand prior decisions, the current state of the architecture, and avoid repeating mistakes.

### 2. During Work (Logging Codebase Changes & Decisions)
As you modify the codebase or make significant architectural, design, or configuration decisions:
- **Action**: Use the `log_decision` tool to record the "why" behind any engineering choices.
  - Required fields:
    - `developer_id`: "Gagan Tak"
    - `agent_tool`: "antigravity"
    - `project_repo`: "modex_final_Test"
    - `decision`: A clear explanation of what was decided and why.
- **Action**: Use the `append_codebase_log` tool to document significant file changes or feature completions.

### 3. Finalization (End of Session)
When concluding your work or wrapping up a major milestone:
- **Action**: Summarize your session using `save_session_memory`.
  - Required fields:
    - `developer_id`: "Gagan Tak"
    - `agent_tool`: "antigravity"
    - `project_repo`: "modex_final_Test"
    - `summary`: A concise description of the completed work.
    - `decisions`: A list of the key decisions made during the session.
- **Action**: Periodically run `compress_context` if logs grow too large.

---
*Note: Read the schemas from `C:\Users\Gagan Tak\.gemini\antigravity-ide\mcp\modex-memory` if you are unsure of the tool arguments.*
