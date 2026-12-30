# Which decision comes next?

Build the smallest tree that covers the task. Mark dependencies with depends_on
(a list of ids). Use priority scope for decisions that change the task, risk for costly
or irreversible choices, result for quality and preference for discretionary details.
Omit optional preferences unless they change the outcome.

Example: when authority is unresolved, do not ask about write limits. After read-only
access is confirmed, remove write-only branches and their links. If writing is allowed,
add the limits and approval point and link them to authority.

Save each answer before rechecking dependent choices. Keep ids stable. The gate
reopens existing descendants when an ancestor changes. For example audience can
affect tone and detail. Recheck them against the conversation and restore those still
supported with evidence. Ask only for missing decisions. Do not reconfirm invalidated
choices until their parents are settled. Remove obsolete branches explicitly.

Each turn, check whether:
- The goal and finish test are concrete and all promised outputs have a format.
- Stakeholders, sources, terms and operational boundaries are unambiguous.
- Every consequential assumption has evidence and conflicts are settled.
- The framework still fits the task. Switch when the task changes.
- Another question would materially change the answer. Stop if it would not.

Run interview_gate.py again after each change. ASK identifies the first available
decision by scope, risk and dependent work. Resolve it from evidence if possible.
READY means the recorded tree is complete. Check for omitted branches yourself.
DRAFT means questions are closed and some decisions remain unresolved.
