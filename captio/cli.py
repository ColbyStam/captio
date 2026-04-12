"""Captio CLI entry point."""

import argparse
import sys


def main():
    parser = argparse.ArgumentParser(prog="captio", description="Model-agnostic agent runtime")
    sub = parser.add_subparsers(dest="command")

    run_parser = sub.add_parser("run", help="Run an agent from a YAML config")
    run_parser.add_argument("agent", help="Path to agent YAML file")
    run_parser.add_argument("--model", help="Model override (e.g. ollama/gemma4, claude-opus-4-6)")
    run_parser.add_argument("--max-steps", type=int, default=10, help="Max agent loop iterations")
    run_parser.add_argument("--sandbox", action="store_true", help="Run tools in Docker sandbox")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    if args.command == "run":
        # TODO: implement in core/loop.py
        print(f"captio: running agent {args.agent} (not yet implemented)")
        print("Follow the build series to implement each layer.")


if __name__ == "__main__":
    main()
