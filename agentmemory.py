#!/usr/bin/env python3
"""
AgentMemory: A lightweight persistent memory tool for AI agents.

Usage:
  agentmemory store <key> <value>  # Store a key-value pair
  agentmemory retrieve <key>       # Retrieve a value by key
  agentmemory delete <key>         # Delete a key
  agentmemory list                 # List all keys
"""

import argparse
import json
import os
from pathlib import Path

MEMORY_FILE = os.path.expanduser("~/.agentmemory.json")


def load_memory():
    """Load memory from JSON file."""
    if not Path(MEMORY_FILE).exists():
        return {}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)


def save_memory(memory):
    """Save memory to JSON file."""
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)


def store(key, value):
    """Store a key-value pair."""
    memory = load_memory()
    memory[key] = value
    save_memory(memory)
    print(f"Stored: {key}")


def retrieve(key):
    """Retrieve a value by key."""
    memory = load_memory()
    return memory.get(key, "Key not found.")


def delete(key):
    """Delete a key."""
    memory = load_memory()
    if key in memory:
        del memory[key]
        save_memory(memory)
        print(f"Deleted: {key}")
    else:
        print("Key not found.")


def list_keys():
    """List all keys."""
    memory = load_memory()
    if not memory:
        print("No keys stored.")
    else:
        for key in memory:
            print(key)


def main():
    parser = argparse.ArgumentParser(description="AgentMemory: Persistent memory for AI agents.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Store command
    store_parser = subparsers.add_parser("store", help="Store a key-value pair.")
    store_parser.add_argument("key", type=str, help="Key to store.")
    store_parser.add_argument("value", type=str, help="Value to store.")

    # Retrieve command
    retrieve_parser = subparsers.add_parser("retrieve", help="Retrieve a value by key.")
    retrieve_parser.add_argument("key", type=str, help="Key to retrieve.")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a key.")
    delete_parser.add_argument("key", type=str, help="Key to delete.")

    # List command
    subparsers.add_parser("list", help="List all keys.")

    args = parser.parse_args()

    if args.command == "store":
        store(args.key, args.value)
    elif args.command == "retrieve":
        print(retrieve(args.key))
    elif args.command == "delete":
        delete(args.key)
    elif args.command == "list":
        list_keys()


if __name__ == "__main__":
    main()