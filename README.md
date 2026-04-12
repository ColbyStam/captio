# Captio

An open-source, model-agnostic agent runtime. Define agents in config, plug in tools via MCP, route between local and cloud models, sandbox execution, schedule recurring jobs. You own every piece.

## Install

```bash
git clone https://github.com/colbyslab/captio.git
cd captio
pip install -e .
```

## Quick Start

```bash
# Run an agent
captio run agents/code_debugger.yaml

# Run with a local model (requires Ollama)
captio run agents/code_debugger.yaml --model ollama/gemma4

# Run with Claude
export ANTHROPIC_API_KEY=sk-...
captio run agents/code_debugger.yaml --model claude-opus-4-6
```

## What It Does

**Agent loop** — Give the agent a goal and tools. It runs autonomously until the job is done or hits a step limit.

**MCP tools** — Plug in any tool via Model Context Protocol. Write a tool server once, every agent can use it. Ships with servers for Postgres, RSS, and Telegram.

**Model routing** — One agent definition works with any model backend. Local via Ollama, or cloud APIs (Anthropic, OpenAI, Google). Switch with a flag.

**Sandboxed execution** — Code execution runs in Docker containers by default. The agent can't touch your real filesystem.

**Scheduling** — Run agents on a cron schedule, unattended, with scoped permissions.

**Safe defaults** — Database tools enforce read-only users, query timeouts, and row-level security out of the box.

## Project Structure

```
captio/
├── captio/
│   ├── core/          # Agent loop and message handling
│   ├── models/        # Model routing (Ollama, Anthropic, OpenAI, Gemini)
│   ├── mcp/           # MCP client for pluggable tools
│   ├── tools/         # Built-in tools (code runner, safe SQL, etc.)
│   ├── sandbox/       # Docker and cloud sandbox execution
│   └── scheduler.py   # Cron-like recurring agent runner
├── servers/           # Example MCP tool servers
├── agents/            # Example agent configs (YAML)
└── docker/            # Sandbox container configs
```

## Requirements

- Python 3.11+
- A model backend: [Ollama](https://ollama.com) (free, local) or an API key
- Docker (optional, for sandboxed execution)

## License

MIT

---

Built in public at [Colby's Lab](https://youtube.com/@colbyslab)
