"""Module 5 lab, part 3: what went wrong in each trace?

Replace each None with one of these causes:

  "no_stop_condition"      nothing in the code limits the loop
  "hidden_tool_error"      a tool failed, but the agent was not told
  "no_context_isolation"   bulky work filled the main agent's context
  "rule_only_in_prompt"    a required step was asked for, but not enforced
  "thin_handover"          a subagent was not given what it needed
"""

DIAGNOSIS = {
    "A": None,
    "B": None,
    "C": None,
    "D": None,
    "E": None,
}
