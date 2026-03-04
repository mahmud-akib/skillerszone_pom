"""
utilities/step_logger.py
Thread-safe per-test step tracker.
Each test calls log_step() to record what it is doing.
The conftest reads step history on failure to embed into the report.
"""

import threading

_lock = threading.Lock()
_steps: dict[str, list[str]] = {}   # test_nodeid -> [step1, step2, …]


def log_step(test_id: str, message: str):
    """Record a step for a given test node ID."""
    with _lock:
        if test_id not in _steps:
            _steps[test_id] = []
        _steps[test_id].append(message)


def get_steps(test_id: str) -> list[str]:
    """Return the list of logged steps for the test."""
    with _lock:
        return list(_steps.get(test_id, []))


def clear_steps(test_id: str):
    """Remove steps once they have been consumed."""
    with _lock:
        _steps.pop(test_id, None)


def clear_all():
    with _lock:
        _steps.clear()
