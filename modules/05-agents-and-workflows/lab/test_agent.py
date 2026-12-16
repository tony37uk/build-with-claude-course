"""Run `pytest` to test your work, or `LAB=solution pytest` for the answer."""
import importlib.util
import os
from pathlib import Path

import pytest

from scripted import ScriptedClaude, say, stop, use

_folder = Path(__file__).parent / ("solution" if os.getenv("LAB") == "solution" else "")


def _load(name):
    spec = importlib.util.spec_from_file_location(f"lab_{name}", _folder / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


lab = _load("agent")


def tool(name, run):
    return lab.Tool(name, f"The {name} tool.", {"type": "object", "properties": {}}, run)


def results(request):
    """The tool results at the end of a request."""
    content = request["messages"][-1]["content"]
    assert isinstance(content, list), "the last message should hold the tool results"
    return content


# --- Part 1: a loop that copes ----------------------------------------------------

def test_01_uses_a_tool_then_answers():
    claude = ScriptedClaude(use(("stock", {"part": "chain"})), say("We have 4."))
    result = lab.run_agent(claude, "Any chains?", [tool("stock", lambda part: f"4 x {part}")])
    assert (result.status, result.text) == ("done", "We have 4.")
    assert results(claude.requests[1])[0]["content"] == "4 x chain"


def test_02_text_before_a_tool_call_is_not_the_answer():
    claude = ScriptedClaude(use(("stock", {}), text="Let me check."), say("We have 4."))
    assert lab.run_agent(claude, "Any chains?", [tool("stock", lambda: "4")]).text == "We have 4."


def test_03_all_results_go_back_in_one_message():
    claude = ScriptedClaude(use(("a", {}), ("b", {})), say("Done"))
    lab.run_agent(claude, "Go", [tool("a", lambda: "1"), tool("b", lambda: "2")])
    assert len(claude.requests) == 2, "answer both calls before asking Claude again"
    messages = claude.requests[1]["messages"]
    assert [m["role"] for m in messages] == ["user", "assistant", "user"]
    assert [r["content"] for r in results(claude.requests[1])] == ["1", "2"]


def test_04_a_failing_tool_does_not_stop_the_agent():
    def broken():
        raise TimeoutError("stock system timed out")
    claude = ScriptedClaude(use(("stock", {})), say("The stock system is down."))
    result = lab.run_agent(claude, "Any chains?", [tool("stock", broken)])
    assert result.status == "done"
    [sent] = results(claude.requests[1])
    assert sent["is_error"] and "timed out" in sent["content"]


def test_05_unknown_tool_is_reported_to_claude():
    claude = ScriptedClaude(use(("stok", {})), say("Sorry"))
    assert lab.run_agent(claude, "Any chains?", [tool("stock", lambda: "4")]).status == "done"
    assert results(claude.requests[1])[0]["is_error"]


def test_06_stops_at_the_turn_limit():
    claude = ScriptedClaude(use(("stock", {})))
    result = lab.run_agent(claude, "Go", [tool("stock", lambda: "4")], max_turns=5)
    assert result.status == "max_turns"
    assert len(claude.requests) == 5


def test_07_stops_at_the_token_budget():
    claude = ScriptedClaude(use(("stock", {}), tokens=400))
    result = lab.run_agent(claude, "Go", [tool("stock", lambda: "4")], token_budget=1_000)
    assert result.status == "over_budget"
    assert len(claude.requests) == 3


@pytest.mark.parametrize("reason, status", [("max_tokens", "cut_off"), ("refusal", "refused")])
def test_08_other_endings_are_not_called_done(reason, status):
    assert lab.run_agent(ScriptedClaude(stop(reason, "The ans")), "Go", []).status == status


def test_09_carries_on_after_a_pause():
    claude = ScriptedClaude(stop("pause_turn", "Searching"), say("Found it"))
    assert lab.run_agent(claude, "Go", []).text == "Found it"
    assert claude.requests[1]["messages"][-1]["role"] == "assistant"


# --- Part 2: rules in code, and subagents -------------------------------------------

def test_10_a_blocked_tool_never_runs():
    deleted = []
    claude = ScriptedClaude(use(("delete", {"path": "/"})), say("I can't do that."))
    result = lab.run_agent(
        claude, "Clean up", [tool("delete", deleted.append)],
        before_tool=lambda name, inputs: "deleting is not allowed" if name == "delete" else None,
    )
    assert deleted == [] and result.status == "done"
    [sent] = results(claude.requests[1])
    assert sent["is_error"] and "not allowed" in sent["content"], "tell Claude why"


def test_11_cannot_finish_before_the_required_step():
    ran = []
    claude = ScriptedClaude(say("Fixed!"), use(("run_tests", {})), say("Fixed and tested."))
    result = lab.run_agent(
        claude, "Fix the bug", [tool("run_tests", lambda: ran.append(1) or "passed")],
        before_finish=lambda messages: None if ran else "run the tests",
    )
    assert result.text == "Fixed and tested."
    assert "run the tests" in str(claude.requests[1]["messages"][-1]["content"])


def test_12_subagent_keeps_its_clutter_to_itself():
    helper = ScriptedClaude(use(("read", {})), say("Supplier 7 is best."))
    research = lab.subagent_tool(
        helper, "research", "Researches one question.", [tool("read", lambda: "9,000 words")],
        system="You research suppliers.",
    )
    main = ScriptedClaude(use(("research", {"task": "Compare prices"})), say("Choose 7."))
    result = lab.run_agent(main, "SECRET PLAN: pick a supplier", [research])
    assert result.text == "Choose 7."
    assert results(main.requests[1])[0]["content"] == "Supplier 7 is best."
    assert "9,000 words" not in str(main.requests)
    assert "SECRET PLAN" not in str(helper.requests), "it sees only its own task"
    assert helper.requests[0]["system"] == "You research suppliers."


def test_13_a_subagent_that_gives_up_says_so():
    helper = ScriptedClaude(use(("read", {})))
    research = lab.subagent_tool(
        helper, "research", "Researches.", [tool("read", lambda: "x")], system="", max_turns=2,
    )
    main = ScriptedClaude(use(("research", {"task": "Go"})), say("Research failed."))
    lab.run_agent(main, "Go", [research])
    assert results(main.requests[1])[0]["is_error"]


# --- Part 3: diagnosis ----------------------------------------------------------------

def test_14_diagnosis():
    answers = {"A": "no_stop_condition", "B": "hidden_tool_error", "C": "no_context_isolation",
               "D": "rule_only_in_prompt", "E": "thin_handover"}
    given = _load("diagnosis").DIAGNOSIS
    wrong = [trace for trace in answers if given.get(trace) != answers[trace]]
    assert not wrong, f"look again at: {', '.join(wrong)}"
