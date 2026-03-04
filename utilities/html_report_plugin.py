"""
utilities/html_report_plugin.py
Fixed for pytest-html 4.x / pytest 8.x / Python 3.14
- report.failed  → report.outcome == "failed"
- report.error   → report.outcome == "error"  (attribute didn't exist)
"""

import os
import base64
import pytest

from utilities.screenshot_manager import take_screenshot
from utilities.step_logger import get_steps, clear_steps


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report  = outcome.get_result()

    # Only act on the actual test body ("call" phase)
    if call.when != "call":
        return

    driver = _get_driver(item)
    steps  = get_steps(item.nodeid)
    clear_steps(item.nodeid)

    # Use report.outcome ("passed" | "failed" | "error") — safe for all pytest versions
    is_failed = report.outcome in ("failed", "error")

    extra = getattr(report, "extras", [])

    # ── Attach step table ────────────────────────────────────────────────────
    if steps:
        step_html = _build_steps_html(steps, failed=is_failed)
        try:
            from pytest_html import extras as html_extras
            extra.append(html_extras.html(step_html))
        except ImportError:
            pass

    # ── On failure: screenshot ────────────────────────────────────────────────
    if is_failed and driver:
        exc = call.excinfo.value if call.excinfo else None
        step_label = steps[-1] if steps else None
        screenshot_path = take_screenshot(
            driver,
            test_name=item.name,
            exc=exc,
            step=step_label
        )
        if screenshot_path and os.path.exists(screenshot_path):
            img_b64  = _img_to_base64(screenshot_path)
            img_name = os.path.basename(screenshot_path)
            img_html = _build_screenshot_html(img_b64, img_name)
            try:
                from pytest_html import extras as html_extras
                extra.append(html_extras.html(img_html))
            except ImportError:
                pass

    report.extras = extra


# ── Helpers ───────────────────────────────────────────────────────────────────

def _get_driver(item):
    for fixture_name in ("driver", "fresh_driver"):
        d = item.funcargs.get(fixture_name)
        if d:
            return d
    return None


def _img_to_base64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")


def _build_steps_html(steps: list, failed: bool) -> str:
    rows = ""
    total = len(steps)
    for idx, step in enumerate(steps, 1):
        is_last = (idx == total)
        if failed and is_last:
            row_style = "background:#ffe6e6;color:#b00020;font-weight:bold;"
            badge = "❌ FAILED STEP"
        else:
            row_style = "background:#f0f8ff;color:#003366;"
            badge = f"Step {idx}"
        rows += (
            f'<tr style="{row_style}border-bottom:1px solid #ccc;">'
            f'<td style="padding:4px 10px;width:120px;font-size:12px;white-space:nowrap;">{badge}</td>'
            f'<td style="padding:4px 10px;font-size:13px;">{step}</td>'
            f'</tr>'
        )
    return (
        f'<details open style="margin:6px 0;">'
        f'<summary style="font-weight:bold;font-size:13px;cursor:pointer;color:#333;">'
        f'📋 Test Steps ({total} steps)</summary>'
        f'<table style="width:100%;border-collapse:collapse;margin-top:4px;border:1px solid #ccc;">'
        f'{rows}'
        f'</table>'
        f'</details>'
    )


def _build_screenshot_html(img_b64: str, filename: str) -> str:
    return (
        f'<details open style="margin:6px 0;">'
        f'<summary style="font-weight:bold;font-size:13px;cursor:pointer;color:#b00020;">'
        f'📸 Screenshot: {filename}</summary>'
        f'<div style="margin-top:6px;">'
        f'<p style="font-size:11px;color:#666;margin:2px 0;">Saved as: {filename}</p>'
        f'<img src="data:image/png;base64,{img_b64}" '
        f'style="max-width:100%;border:2px solid #b00020;border-radius:4px;margin-top:4px;" />'
        f'</div>'
        f'</details>'
    )
