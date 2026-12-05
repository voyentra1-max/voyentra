#!/usr/bin/env python3
"""Read-only structural and governance validation for Voyentra Kanban."""

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
KANBAN = ROOT / "docs" / "kanban"

ERRORS = []
WARNINGS = []


def fail(message):
    ERRORS.append(message)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Cannot read {path.relative_to(ROOT)}: {exc}")
        return None


def validate_schema(instance, schema, registry, label):
    validator = Draft202012Validator(
        schema,
        registry=registry,
        format_checker=FormatChecker()
    )
    for error in validator.iter_errors(instance):
        location = ".".join(str(part) for part in error.absolute_path)
        fail(f"{label}{'.' + location if location else ''}: {error.message}")


def unique_index(records, key, label):
    result = {}
    for record in records:
        value = record.get(key)
        if value in result:
            fail(f"Duplicate {label}: {value}")
        else:
            result[value] = record
    return result


def check_dependency_cycles(tasks):
    graph = {
        task["id"]: task.get("dependencies", [])
        for task in tasks
    }
    visited = set()
    active = set()

    def visit(node, path):
        if node in active:
            fail("Dependency cycle detected: " + " -> ".join(path + [node]))
            return
        if node in visited:
            return

        active.add(node)
        for dependency in graph.get(node, []):
            visit(dependency, path + [node])
        active.remove(node)
        visited.add(node)

    for task_id in graph:
        visit(task_id, [])



def validate_history(history_path, history_schema, registry, task_index, milestone_index):
    """Validate append-only history structure and event-chain consistency."""
    import uuid

    if not history_path.exists():
        WARNINGS.append(
            "History validation skipped: history.jsonl has not been initialized."
        )
        return

    validator = Draft202012Validator(
        history_schema,
        registry=registry
    )

    seen_event_ids = set()
    latest_values = {}
    previous_event_values = {}
    event_count = 0

    allowed_fields = {
        "TASK": {
            "workstream", "title", "description", "priority", "status",
            "authority", "dependencies", "acceptance_criteria", "evidence",
            "source", "owner", "target_date", "notes", "record_kind"
        },
        "MILESTONE": {
            "name", "authority", "status", "status_source",
            "execution_gate", "description"
        }
    }

    try:
        lines = history_path.read_text(encoding="utf-8").splitlines()
    except Exception as exc:
        fail(f"Cannot read history.jsonl: {exc}")
        return

    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            fail(f"history.jsonl line {line_number}: blank lines are not permitted")
            continue

        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            fail(f"history.jsonl line {line_number}: invalid JSON: {exc}")
            continue

        event_count += 1
        label = f"history.jsonl line {line_number}"

        for error in validator.iter_errors(event):
            location = ".".join(str(part) for part in error.absolute_path)
            fail(f"{label}{'.' + location if location else ''}: {error.message}")

        event_id = event.get("event_id")
        try:
            parsed_uuid = uuid.UUID(event_id)
            if str(parsed_uuid) != event_id:
                fail(f"{label}: event_id must use canonical UUID notation")
        except (ValueError, TypeError, AttributeError):
            fail(f"{label}: invalid event UUID")
            parsed_uuid = None

        if parsed_uuid is not None:
            if event_id in seen_event_ids:
                fail(f"{label}: duplicate event_id {event_id}")
            seen_event_ids.add(event_id)

        timestamp = event.get("occurred_at", "")
        try:
            if not isinstance(timestamp, str) or not re.fullmatch(
                r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?Z",
                timestamp
            ):
                raise ValueError("timestamp must use UTC Z notation")
            parsed_time = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            if parsed_time.tzinfo is None or parsed_time.utcoffset() != timezone.utc.utcoffset(parsed_time):
                raise ValueError("timestamp is not UTC")
        except (ValueError, TypeError):
            fail(f"{label}: invalid UTC timestamp or calendar date")

        record_type = event.get("record_type")
        record_id = event.get("record_id")
        field = event.get("field")
        event_type = event.get("event_type")

        if record_type == "TASK":
            record = task_index.get(record_id)
        elif record_type == "MILESTONE":
            record = milestone_index.get(record_id)
        else:
            record = None

        if record is None:
            fail(f"{label}: unknown {record_type} record {record_id}")
            continue

        if field not in allowed_fields.get(record_type, set()):
            fail(f"{label}: field {field!r} is not an allowed {record_type} field")
            continue

        if event_type == "STATUS_CHANGED" and field != "status":
            fail(f"{label}: STATUS_CHANGED must target the status field")
        elif event_type == "AUTHORITY_CHANGED" and field != "authority":
            fail(f"{label}: AUTHORITY_CHANGED must target the authority field")
        elif event_type == "FIELD_UPDATED" and field in {"status", "authority"}:
            fail(f"{label}: status and authority changes require dedicated event types")

        key = (record_type, record_id, field)
        previous_value = event.get("previous_value")
        new_value = event.get("new_value")

        if previous_value == new_value:
            fail(f"{label}: previous_value and new_value must differ")

        if key in previous_event_values:
            if previous_value != previous_event_values[key]:
                fail(
                    f"{label}: previous_value does not match the preceding "
                    f"event for {record_id}.{field}"
                )

        previous_event_values[key] = new_value
        latest_values[key] = (new_value, label)

    for (record_type, record_id, field), (latest_value, label) in latest_values.items():
        index = task_index if record_type == "TASK" else milestone_index
        current_value = index[record_id].get(field)

        if latest_value != current_value:
            fail(
                f"{label}: latest history value for {record_id}.{field} "
                f"does not match the current register value"
            )

    print(f"History events: {event_count}")

def main():
    parser = argparse.ArgumentParser(description="Validate Voyentra Kanban registers.")
    parser.add_argument(
        "--tasks-file",
        type=Path,
        default=KANBAN / "tasks.json",
        help="Task register to validate; defaults to the canonical register."
    )
    parser.add_argument(
        "--milestones-file",
        type=Path,
        default=KANBAN / "milestones.json",
        help="Milestone register to validate; defaults to the canonical register."
    )
    args = parser.parse_args()

    task_schema = load_json(KANBAN / "task.schema.json")
    task_register_schema = load_json(KANBAN / "task-register.schema.json")
    milestone_schema = load_json(KANBAN / "milestone.schema.json")
    milestone_register_schema = load_json(KANBAN / "milestone-register.schema.json")
    history_schema = load_json(KANBAN / "history.schema.json")

    tasks_register = load_json(args.tasks_file.resolve())
    milestones_register = load_json(args.milestones_file.resolve())

    required = [
        task_schema, task_register_schema, milestone_schema,
        milestone_register_schema, history_schema,
        tasks_register, milestones_register
    ]
    if any(item is None for item in required):
        return 1

    for schema in (
        task_schema, task_register_schema,
        milestone_schema, milestone_register_schema, history_schema
    ):
        try:
            Draft202012Validator.check_schema(schema)
        except Exception as exc:
            fail(f"Invalid JSON Schema ({schema.get('title', 'unknown')}): {exc}")

    registry = Registry()
    registry = registry.with_resource(
        task_schema["$id"], Resource.from_contents(task_schema)
    )
    registry = registry.with_resource(
        "https://voyentra.local/schemas/task.schema.json",
        Resource.from_contents(task_schema)
    )
    registry = registry.with_resource(
        milestone_schema["$id"], Resource.from_contents(milestone_schema)
    )
    registry = registry.with_resource(
        history_schema["$id"], Resource.from_contents(history_schema)
    )

    errors_before_register_validation = len(ERRORS)

    validate_schema(
        tasks_register, task_register_schema, registry, "tasks.json"
    )
    validate_schema(
        milestones_register, milestone_register_schema, registry, "milestones.json"
    )

    register_schema_failed = len(ERRORS) > errors_before_register_validation

    tasks = tasks_register.get("tasks", [])
    milestones = milestones_register.get("milestones", [])

    task_index = unique_index(tasks, "id", "task ID")
    milestone_index = unique_index(milestones, "id", "milestone ID")

    if tasks_register.get("task_count") != len(tasks):
        fail(
            f"tasks.json task_count is {tasks_register.get('task_count')}, "
            f"but contains {len(tasks)} records"
        )

    for task in tasks:
        task_id = task.get("id", "<missing>")

        if register_schema_failed:
            continue
        milestone_id = task.get("milestone_id")

        if milestone_id not in milestone_index:
            fail(f"{task_id}: references missing milestone {milestone_id}")

        if task.get("authority") == "PROPOSED" and task.get("status") != "NOT_STARTED":
            fail(f"{task_id}: proposed task must remain NOT_STARTED")

        if (
            task.get("status") == "COMPLETE"
            and task.get("record_kind") == "TASK"
            and not task.get("evidence")
        ):
            fail(f"{task_id}: completed task has no evidence")

        for dependency in task.get("dependencies", []):
            if dependency not in task_index:
                fail(f"{task_id}: references missing dependency {dependency}")
            if dependency == task_id:
                fail(f"{task_id}: cannot depend on itself")

    check_dependency_cycles(tasks)

    for milestone in milestones:
        milestone_id = milestone.get("id", "<missing>")

        if register_schema_failed:
            continue
        if (
            milestone.get("authority") == "PROPOSED"
            and milestone.get("status") != "NOT_STARTED"
        ):
            fail(f"{milestone_id}: proposed milestone must remain NOT_STARTED")

    validate_history(
        KANBAN / "history.jsonl",
        history_schema,
        registry,
        task_index,
        milestone_index
    )

    print("VOYENTRA KANBAN VALIDATION")
    print("=" * 36)
    print(f"Tasks: {len(tasks)}")
    print(f"Milestones: {len(milestones)}")
    print(f"Unique task IDs: {len(task_index)}")
    print(f"Unique milestone IDs: {len(milestone_index)}")
    print(f"Dependencies: {sum(len(t.get('dependencies', [])) for t in tasks)}")
    print("Task authority:", dict(Counter(t["authority"] for t in tasks)))
    print("Milestone authority:", dict(Counter(m["authority"] for m in milestones)))
    print("Task statuses:", dict(Counter(t["status"] for t in tasks)))
    print("Milestone statuses:", dict(Counter(m["status"] for m in milestones)))

    for warning in WARNINGS:
        print("WARNING:", warning)

    if ERRORS:
        print("\nVALIDATION: FAILED")
        for error in ERRORS:
            print("ERROR:", error)
        return 1

    print("\nVALIDATION: PASS")
    print("No register data was modified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
