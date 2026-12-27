# What to check, by architecture

Test the parts before the whole. An end-to-end failure says something broke. A part-level check says where.

## Retrieval

Label which passages answer each question, then measure retrieval without the model.

- **Hit rate**: did any useful passage arrive? **Recall@k**: how many of the useful ones?
- **Precision@k**: how much of what arrived was useful?
- **MRR**: how high was the first useful one? **NDCG**: is the whole order good?

Then judge the answer for groundedness: supported claims divided by all claims. A grounded answer can still be wrong when the wrong passage arrived, so read both numbers together.

## Tools

Check in code: right tool, right arguments, required step present, forbidden step absent, no invented tool, sensible behaviour after an error. Then check the real record. "Your return is booked" passes only when the return exists.

When a step must always happen, make the code require it. An instruction in a prompt is a request.

## Routers

Exact match against a labelled set, with a confusion table. Include ambiguous and out-of-scope requests. Score the router apart from the specialist it chose.

## Agents

- **Outcome** first: is the end state right?
- **Path** second: forbidden actions, missed approvals, loops, repeated calls, cost. Accept any safe path. Do not demand one exact order unless order matters.
- Mark the **first** wrong turn. Later errors are often its echo.
- Report pass@k when one success is enough, and pass^k when every attempt must work. At 75% per try and k = 3 those are 98% and 42%. Agents that act for users usually need the second.
- With several agents, also check the handoff: was the goal, the context and the authority passed on, and did anyone verify the result?

## Long conversations

Look for forgotten facts, dropped instructions, contradictions and repeated questions. Use a session target, or replay a real conversation up to the turn before the failure and test the next answer. Scripted users repeat exactly. Simulated users explore more, and need checking themselves.

## Money, permissions and other people's data

Use code and state checks, never a judge alone. Test that approval cannot be skipped, that a retry does not act twice, and that one tenant cannot see another. The bar is 100%, and one failure blocks release.
