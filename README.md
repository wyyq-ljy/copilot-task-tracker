# copilot-task-tracker

A simple Python command-line task tracker. Tasks are saved in `tasks.json` in
the current directory.

## Requirements

- Python 3.8 or later

## Usage

Add tasks, list them, mark one as complete, and delete one by its ID:

```bash
python3 task_tracker.py add "Write project proposal"
python3 task_tracker.py add "Review pull request"
python3 task_tracker.py list
python3 task_tracker.py done 1
python3 task_tracker.py delete 2
```

The list displays `[ ]` for an open task and `[x]` for a completed task. Use
`--data-file` before the command to choose a different JSON file:

```bash
python3 task_tracker.py --data-file ./data/my-tasks.json list
```

## Tests

Install pytest and run the test suite:

```bash
python3 -m pip install pytest
python3 -m pytest
```
