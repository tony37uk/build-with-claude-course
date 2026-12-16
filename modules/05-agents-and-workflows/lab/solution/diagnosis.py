"""Module 5 lab, part 3: answers, with the fix for each."""

DIAGNOSIS = {
    # Limit the turns and tokens in code. Also stop when a call repeats unchanged.
    "A": "no_stop_condition",
    # Return the failure as an error result, so that Claude can report or retry it.
    "B": "hidden_tool_error",
    # Give each supplier, or small group, to a subagent that returns a short summary.
    "C": "no_context_isolation",
    # Check in code, before the agent may finish, that the tests ran and passed.
    "D": "rule_only_in_prompt",
    # Pass on every requirement. A subagent sees only what is in its task.
    "E": "thin_handover",
}
