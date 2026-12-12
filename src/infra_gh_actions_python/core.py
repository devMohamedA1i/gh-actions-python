"""Reusable GitHub Actions workflow templates for Python."""
# ruff: noqa: E501

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

WORKFLOWS = {
    "python-ci": """name: Python CI\non:\n  workflow_call:\n    inputs:\n      python-version:\n        type: str\n        default: "3.12"\njobs:\n  test:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-python@v5\n        with:\n          python-version: ${{ inputs.python-version }}\n          cache: pip\n      - run: pip install -e \".[dev]\"\n      - run: ruff check .\n      - run: ruff format --check .\n      - run: mypy src\n      - run: pytest -q\n""",
    "python-publish": """name: Python Publish\non:\n  workflow_call:\njobs:\n  publish:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: actions/setup-python@v5\n        with:\n          python-version: "3.12"\n          cache: pip\n      - run: pip install build twine\n      - run: python -m build\n      - run: twine check dist/*\n""",
    "container-publish": """name: Container Publish\non:\n  workflow_call:\n    inputs:\n      image:\n        type: str\n        required: true\njobs:\n  publish:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - uses: docker/setup-qemu-action@v3\n      - uses: docker/setup-buildx-action@v3\n      - uses: docker/login-action@v3\n      - uses: docker/build-push-action@v6\n        with:\n          platforms: linux/amd64,linux/arm64\n          tags: ${{ inputs.image }}:latest\n""",
}


@dataclass(frozen=True, slots=True)
class Finding:
    rule: str
    message: str

    def to_dict(self):
        return {"rule": self.rule, "message": self.message}


def list_workflows():
    return sorted(WORKFLOWS)


def render(name):
    try:
        return WORKFLOWS[name]
    except KeyError:
        raise ValueError(f"unknown workflow: {name}") from None


def validate_workflow(text):
    findings = []
    try:
        data = yaml.safe_load(text) or {}
    except yaml.YAMLError as exc:
        return [Finding("invalid_yaml", str(exc))]
    trigger = data.get(True) or data.get("on") or {}
    if "workflow_call" not in trigger:
        findings.append(
            Finding("missing_workflow_call", "reusable workflow must trigger on workflow_call")
        )
    jobs = data.get("jobs") or {}
    if not jobs:
        findings.append(Finding("missing_jobs", "workflow must define jobs"))
    joined = str(data)
    if "actions/checkout" not in joined:
        findings.append(Finding("missing_checkout", "workflow should check out the repository"))
    return findings


def validate_file(path):
    return validate_workflow(Path(path).read_text(encoding="utf-8"))
