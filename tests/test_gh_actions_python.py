from infra_gh_actions_python import list_workflows, render, validate_workflow
from infra_gh_actions_python.cli import main


def test_templates_valid():
    assert list_workflows() == ["container-publish", "python-ci", "python-publish"]
    for name in list_workflows():
        assert validate_workflow(render(name)) == []


def test_validator_flags_missing_call():
    findings = validate_workflow("name: x\non: [push]\njobs:\n  a:\n    runs-on: ubuntu-latest\n")
    assert {f.rule for f in findings} == {"missing_workflow_call", "missing_checkout"}


def test_cli_render_validate(tmp_path, capsys):
    out = tmp_path / "ci.yml"
    assert main(["render", "python-ci", "--output", str(out)]) == 0
    assert main(["validate", str(out), "--fail-on-findings"]) == 0
    assert "findings: 0" in capsys.readouterr().out
