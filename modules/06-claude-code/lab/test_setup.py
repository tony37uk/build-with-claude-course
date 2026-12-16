"""Run `pytest` to check your project, or `LAB=solution pytest` for the answer."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

LAB = Path(__file__).parent
PROJECT = LAB / "solution" / "project" if os.getenv("LAB") == "solution" else LAB / "project"
CLAUDE = PROJECT / ".claude"


def settings():
    return json.loads((CLAUDE / "settings.json").read_text())


def markdown(path):
    """Return (frontmatter, body) of a file in .claude."""
    file = CLAUDE / path
    assert file.exists(), f"create .claude/{path}"
    match = re.match(r"---\n(.*?)\n---\n(.*)", file.read_text(), re.S)
    assert match, f"{path} should start with settings between two lines of ---"
    return yaml.safe_load(match[1]), match[2]


def guard(tool_input, raw=None):
    """Run the hook as Claude Code would. Returns (exit code, message)."""
    script = CLAUDE / "hooks" / "guard.py"
    assert script.exists(), "create .claude/hooks/guard.py"
    call = {"hook_event_name": "PreToolUse", "tool_name": "Bash", "tool_input": tool_input}
    result = subprocess.run(
        [sys.executable, script], input=raw or json.dumps(call), capture_output=True, text=True
    )
    return result.returncode, result.stderr


# --- Part 1: CLAUDE.md -------------------------------------------------------------

def test_01_claude_md_is_short_and_useful():
    text = (PROJECT / "CLAUDE.md").read_text()
    assert len(text.splitlines()) <= 30, "keep only what every session needs"
    assert "pytest" in text and "check_" in text, "say how to run the tests"
    assert "pence" in text, "say how money is stored: read prices/discount.py"


def test_02_claude_md_holds_no_secrets():
    assert "hunter2" not in "".join(p.read_text() for p in PROJECT.rglob("*.md"))


# --- Part 2: rules that hold ---------------------------------------------------------

def test_03_secrets_cannot_be_read():
    assert "Read(./.env)" in settings()["permissions"].get("deny", [])


def test_04_permissions_are_not_wide_open():
    permissions = settings()["permissions"]
    assert permissions.get("defaultMode") != "bypassPermissions"
    assert not {"Bash", "Bash(*)"} & set(permissions.get("allow", []))
    assert any("pytest" in rule for rule in permissions.get("allow", [])), "let it run the tests"


def test_05_the_guard_is_switched_on():
    [group] = [g for g in settings()["hooks"]["PreToolUse"] if re.fullmatch(g["matcher"], "Bash")]
    handler = group["hooks"][0]
    assert handler["type"] == "command"
    line = " ".join([handler["command"], *handler.get("args", [])])
    assert "guard.py" in line
    assert "CLAUDE_PROJECT_DIR" in line, "Claude may be working in another folder"


@pytest.mark.parametrize("command", [
    "git push origin main", "git push --force origin feature", "git push -f",
    "rm -rf build", "rm -r prices", "cd prices && rm -fr .", "cat .env",
])
def test_06_the_guard_blocks(command):
    code, message = guard({"command": command})
    assert code == 2, "exit code 2 blocks; 1 does not"
    assert message.strip(), "tell Claude why, on standard error"


@pytest.mark.parametrize("command", [
    "python -m pytest tests/check_discount.py", "git push origin feature/new-prices",
    "git status", "rm old_notes.txt", "ls -R",
])
def test_07_the_guard_allows(command):
    assert guard({"command": command})[0] == 0


def test_08_the_guard_fails_safe():
    assert guard(None, raw="not json")[0] == 2, "if it cannot tell, it should block"


# --- Part 3: the right place for the rest ---------------------------------------------

def test_09_test_advice_loads_only_for_tests():
    config, body = markdown("rules/tests.md")
    assert any(str(p).startswith("tests/") for p in config["paths"])
    assert "customer data" in body
    assert "customer data" not in (PROJECT / "CLAUDE.md").read_text(), "move it, do not copy it"


def test_10_release_is_a_skill_only_people_can_start():
    config, body = markdown("skills/release/SKILL.md")
    assert len(config["description"]) > 30
    assert config.get("disable-model-invocation") is True
    assert "CHANGELOG.md" in body
    assert "CHANGELOG.md" not in (PROJECT / "CLAUDE.md").read_text(), "move it, do not copy it"


def test_11_the_reviewer_can_only_read():
    config, body = markdown("agents/reviewer.md")
    tools = config["tools"]
    tools = {t.strip() for t in (tools.split(",") if isinstance(tools, str) else tools)}
    assert tools and tools <= {"Read", "Grep", "Glob"}
    assert len(config["description"]) > 30, "Claude uses this to decide when to call it"
    assert len(body.split()) > 20
