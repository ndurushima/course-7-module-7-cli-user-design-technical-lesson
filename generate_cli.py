"""
Entry point for the CLI tool.
"""

# TODO: Import the main function from lib.cli_tool

# TODO: Create an if __name__ == "__main__" block
# Inside it, call main()

import argparse
def main():
    def add_task(args):
        print(f"✅ Task added: {args.description}")

    def list_tasks(args):
        print("📋 Listing all tasks...")


    parser = argparse.ArgumentParser(description="Task Manager CLI")
    subparsers = parser.add_subparsers()

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Description of the task")
    add_parser.set_defaults(func=add_task)

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.set_defaults(func=list_tasks)

    args = parser.parse_args()

    # Handle missing command
    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()