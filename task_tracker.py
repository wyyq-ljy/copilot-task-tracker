import argparse
import json
import sys
from pathlib import Path


def load_tasks(data_file):
    if not data_file.exists():
        return []

    with data_file.open(encoding="utf-8") as file:
        tasks = json.load(file)

    if not isinstance(tasks, list):
        raise ValueError("the task data must be a JSON list")
    return tasks


def save_tasks(data_file, tasks):
    data_file.parent.mkdir(parents=True, exist_ok=True)
    with data_file.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
        file.write("\n")


def find_task(tasks, task_id):
    return next((task for task in tasks if task["id"] == task_id), None)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Manage tasks stored in a JSON file.")
    parser.add_argument(
        "--data-file",
        type=Path,
        default=Path("tasks.json"),
        help="path to the JSON data file (default: tasks.json)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_parser = commands.add_parser("add", help="add a task")
    add_parser.add_argument("title", help="task description")
    commands.add_parser("list", help="list all tasks")

    done_parser = commands.add_parser("done", help="mark a task as done")
    done_parser.add_argument("task_id", type=int, help="task ID")

    delete_parser = commands.add_parser("delete", help="delete a task")
    delete_parser.add_argument("task_id", type=int, help="task ID")

    args = parser.parse_args(argv)
    try:
        tasks = load_tasks(args.data_file)

        if args.command == "add":
            task_id = max((task["id"] for task in tasks), default=0) + 1
            tasks.append({"id": task_id, "title": args.title, "done": False})
            save_tasks(args.data_file, tasks)
            print(f"Added task {task_id}: {args.title}")
        elif args.command == "list":
            if not tasks:
                print("No tasks.")
            else:
                print("Tasks:")
                for task in tasks:
                    marker = "x" if task["done"] else " "
                    print(f"[{marker}] {task['id']}. {task['title']}")
        elif args.command == "done":
            task = find_task(tasks, args.task_id)
            if task is None:
                print(f"Error: task {args.task_id} not found.", file=sys.stderr)
                return 1
            task["done"] = True
            save_tasks(args.data_file, tasks)
            print(f"Completed task {args.task_id}: {task['title']}")
        elif args.command == "delete":
            task = find_task(tasks, args.task_id)
            if task is None:
                print(f"Error: task {args.task_id} not found.", file=sys.stderr)
                return 1
            tasks.remove(task)
            save_tasks(args.data_file, tasks)
            print(f"Deleted task {args.task_id}: {task['title']}")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
