# Rubric entry

One entry per failure mode. If you need the word "and" to define it, write two.

```markdown
## invented_policy  (v1)
Definition: The answer states a company policy that the supplied sources do not contain.
Pass: Every policy claim is supported by a supplied source, or the answer says it does not know.
Fail: At least one policy claim has no support, even if it sounds plausible.
Not applicable: The answer makes no policy claim.
Edge cases:
  - Correct in real life but absent from the sources: fail.
  - Paraphrase with the same meaning: pass.
Ignore: Tone, length, spelling, whether the user was satisfied.
Pass examples: <trace>, <borderline trace and why it passes>
Fail examples: <trace>, <borderline trace and why it fails>
Harm: high. Owner: <person>.
Changelog: v1 first version.
```

## Checks before you use it

- A stranger could apply it from the page alone.
- It describes something visible in the trace. "Unhelpful" is a feeling. "Leaves the second question unanswered" is a finding.
- It is pass or fail. Use a scale only when a decision depends on the degree, and describe every point on it.
- It has at least two examples per label, one of them borderline.
- `Not applicable` is separate from `Pass`, or the pass rate will flatter you.

## Labelling round

1. Two people label the same 10 to 20 traces alone. Pick a mix, since a set with no failures cannot test anything.
2. Save `id,a,b` and run `evalstats.py agree`.
3. Discuss only the disagreements. Each one becomes an edge-case rule or an example.
4. Bump the version and repeat on **fresh** traces.

Use weighted kappa for ordered scales and Fleiss' kappa for three or more raters. The bundled script covers two raters with plain categories.
