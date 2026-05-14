# AgentMemory

**A lightweight persistent memory tool for AI agents.**

AgentMemory provides a simple CLI for storing, retrieving, and managing key-value pairs. Designed for AI agents, but useful for any project needing persistent memory with minimal dependencies.

## Features
- **Store**: Save key-value pairs.
- **Retrieve**: Fetch values by key.
- **Delete**: Remove keys.
- **List**: Show all keys.
- **Zero dependencies**: Only Python 3.8+ required.

## Installation
```bash
pip install --user .
```

## Usage
```bash
# Store a key-value pair
agentmemory store api_key "12345-abcde"

# Retrieve a value
agentmemory retrieve api_key

# Delete a key
agentmemory retrieve api_key

# List all keys
agentmemory list
```

## Technical Architecture
- **Storage**: JSON file at `~/.agentmemory.json`.
- **API**: Python CLI with `argparse`.
- **Performance**: Instant reads/writes for small datasets.

## Why AgentMemory?
- **Simpler** than MemoryCrystal or LangChain memory.
- **Standalone** (no MCP server or plugins required).
- **CLI-first** for easy integration with existing agents.

## License
MIT