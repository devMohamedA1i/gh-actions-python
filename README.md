# infra-gh-actions-python

Reusable GitHub Actions workflows for Ruff lint, MyPy, Pytest matrices, and package/container publishing.

Built in Python for DevOps, application security, and backend infrastructure—container-ready, auditable, and tested offline.

## Problem

Every Python repo redefines CI slightly differently. These reusable workflows give consistent Python setup, caching, lint, typecheck, test, and publishing behaviour.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Render the CI workflow:

```bash
infra-gh-actions-python render python-ci --output .github/workflows/python-ci.yml
```

3. Validate a workflow:

```bash
infra-gh-actions-python validate .github/workflows/python-ci.yml --fail-on-findings
```

## Architecture

Templates live in `WORKFLOWS` as YAML strings. The validator parses YAML (noting YAML 1.1 `on:` becomes boolean True) and checks `workflow_call`, jobs, and checkout presence. Consumers call the workflow with `uses:` and optional inputs.

## Usage

```yaml
jobs:
  python:
    uses: owner/infra-gh-actions-python/.github/workflows/python-ci.yml@main
    with:
      python-version: "3.12"
```

CLI commands: `list`, `render {python-ci,python-publish,container-publish} [--output PATH]`, and `validate PATH [--json] [--fail-on-findings]`.

## License

Apache-2.0. See [LICENSE](LICENSE).
