# Trace readiness

Exact capture code lives in `instrument-llm-analytics`. The full event schema lives in `exploring-llm-traces`. This is the checklist for deciding whether a trace can support an evaluation.

| An evaluator needs | Look for |
| --- | --- |
| One unit of work | One `$ai_trace_id` per request, on every generation and span |
| The conversation | `$ai_session_id` on every generation. Session evaluations never fire without it. It is not `$session_id` |
| Order and nesting | `$ai_span_id` and `$ai_parent_id`, with readable `$ai_span_name` values |
| What the model saw | `$ai_input`, with system prompt, history and retrieved text |
| What it said and tried | `$ai_output_choices` and `$ai_tools_called` |
| What tools received and returned | One `$ai_span` per tool or retrieval call, with `$ai_input_state` and `$ai_output_state`, errors included |
| Cost and speed | `$ai_model`, `$ai_provider`, tokens, cost, `$ai_latency` |
| Loud failures | `$ai_is_error` and `$ai_http_status` |
| What changed | Your own properties for prompt version, release, feature and environment |

## Traps

- **Retrieval left out.** Without the retrieved text and its source ids, you cannot tell a retrieval miss from an invention.
- **Tool errors swallowed.** Record the raw error. A model that turns a timeout into "that order does not exist" looks fine otherwise.
- **Streams, retries and fallbacks.** Record each attempt. Capture the final streamed text and the model that actually answered.
- **Late trace event.** Emit `$ai_trace` last, with the final input and output.
- **Expiring content.** Heavy content sits on `posthog.ai_events` with limited retention (30 days by default). Copy cases you will keep into your suite, redacted.
- **Test traffic.** Tag it so it never counts as production.
- **Secrets and personal data.** Redact before capture. Keep field names, so the evaluator still sees that a value was present.

A `true` or `false` evaluation result is stored as text. Compare with `'true'`, and drop skipped and not-applicable results from the denominator. Report how many you dropped.
