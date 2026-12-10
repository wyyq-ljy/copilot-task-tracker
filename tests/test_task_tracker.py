import json
import subprocess
import sys
from pathlib import Path


APP = Path(__file__).resolve().parents[1] / "task_tracker.py"


def run_cli(data_file, *args):
    return subprocess.run(
        [
            sys.executable,
            str(APP),
            "--data-file",
            str(data_file),
            *args,
        ],
        capture_output=True,
        text=True,
        check=False,
    )


def test_add_and_list_tasks(tmp_path):
    data_file = tmp_path / "tasks.json"

    added = run_cli(data_file, "add", "First task")
    assert added.returncode == 0
    assert added.stdout.strip() == "Added task 1: First task"

    listed = run_cli(data_file, "list")
    assert listed.returncode == 0
    assert listed.stdout.splitlines() == ["Tasks:", "[ ] 1. First task"]

    assert json.loads(data_file.read_text(encoding="utf-8")) == [
        {"id": 1, "title": "First task", "done": False}
    ]


def test_done_marks_task_complete(tmp_path):
    data_file = tmp_path / "tasks.json"
    run_cli(data_file, "add", "Finish report")

    completed = run_cli(data_file, "done", "1")
    assert completed.returncode == 0
    assert "Completed task 1: Finish report" in completed.stdout

    listed = run_cli(data_file, "list")
    assert "[x] 1. Finish report" in listed.stdout


def test_delete_removes_task(tmp_path):
    data_file = tmp_path / "tasks.json"
    run_cli(data_file, "add", "Temporary task")

    deleted = run_cli(data_file, "delete", "1")
    assert deleted.returncode == 0
    assert "Deleted task 1: Temporary task" in deleted.stdout
    assert run_cli(data_file, "list").stdout.strip() == "No tasks."


def test_missing_task_returns_error(tmp_path):
    result = run_cli(tmp_path / "tasks.json", "done", "42")

    assert result.returncode == 1
    assert result.stderr.strip() == "Error: task 42 not found."


def test_list_without_data_file_is_empty(tmp_path):
    result = run_cli(tmp_path / "not-created.json", "list")

    assert result.returncode == 0
    assert result.stdout.strip() == "No tasks."
