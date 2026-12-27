#!/usr/bin/env python3
"""Small, dependency-free statistics for AI evaluations.

agree   labels.csv   id,a,b                         two raters: raw agreement and Cohen's kappa
judge   test.csv     id,human,judge                 pass/fail: catch rate, clear rate, 95% ranges
compare runs.csv     id,check,before,after          pass/fail: flips and exact McNemar per check
trials  trials.csv   id,outcome (one row per try)   pass@k and pass^k
gate    results.csv  id,check,outcome --bar c=0.95  exits 1 when any check misses its bar
selftest
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from math import comb, sqrt


def die(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(2)


def kappa(pairs):
    n = len(pairs)
    observed = sum(a == b for a, b in pairs) / n
    left, right = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    chance = sum(left[label] * right[label] for label in left) / n**2
    return observed, chance, None if chance == 1 else (observed - chance) / (1 - chance)


def wilson(hits, n, z=1.959964):
    if n == 0:
        return None
    p, d = hits / n, 1 + z * z / n
    mid = (p + z * z / (2 * n)) / d
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, mid - half), min(1.0, mid + half)


def mcnemar(fixed, broken):
    n = fixed + broken
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(fixed, broken) + 1)) / 2**n)


def pass_at_k(hits, n, k):
    """Chance that k tries drawn from these n include a pass, and that all k pass."""
    return 1 - comb(n - hits, k) / comb(n, k), comb(hits, k) / comb(n, k)


def read(path, columns, verdicts=()):
    try:
        with open(path, newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            missing = [c for c in columns if c not in (reader.fieldnames or [])]
            if missing:
                die(f"{path} needs columns {','.join(columns)}; missing {','.join(missing)}")
            rows = [{c: (row[c] or "").strip() for c in columns} for row in reader]
    except OSError as error:
        die(str(error))
    if not rows:
        die(f"{path} has no rows")
    for number, row in enumerate(rows, 2):
        for column in columns:
            if not row[column]:
                die(f"{path}:{number} has an empty {column}")
        for column in verdicts:
            row[column] = row[column].lower()
            if row[column] not in ("pass", "fail"):
                die(f"{path}:{number} {column} must be pass or fail, got {row[column]!r}")
    return rows


def unique(rows, *columns):
    seen = Counter(tuple(row[c] for c in columns) for row in rows)
    repeated = [" / ".join(key) for key, count in seen.items() if count > 1]
    if repeated:
        die(f"duplicate {'+'.join(columns)}: {', '.join(repeated[:5])}")


def rate(name, hits, n):
    if n == 0:
        return f"{name}: no cases, cannot be measured"
    low, high = wilson(hits, n)
    return f"{name}: {hits}/{n} = {hits / n:.0%} (95% range {low:.0%} to {high:.0%})"


def cmd_agree(args):
    rows = read(args.file, ("id", "a", "b"))
    unique(rows, "id")
    observed, chance, k = kappa([(r["a"], r["b"]) for r in rows])
    print(f"traces: {len(rows)}\nraw agreement: {observed:.0%}\nexpected by chance: {chance:.0%}")
    if k is None:
        print("kappa: undefined, both raters used one label. Add traces of the other kind")
    else:
        verdict = "strong" if k > 0.8 else "workable" if k > 0.6 else "too low, fix the rubric"
        print(f"kappa: {k:.2f} ({verdict})")
    print("disagreements: " + (", ".join(r["id"] for r in rows if r["a"] != r["b"]) or "none"))


def cmd_judge(args):
    rows = read(args.file, ("id", "human", "judge"), ("human", "judge"))
    unique(rows, "id")
    c = Counter((r["human"], r["judge"]) for r in rows)
    caught, missed = c["fail", "fail"], c["fail", "pass"]
    cleared, false_alarm = c["pass", "pass"], c["pass", "fail"]
    print(rate("catch rate, real failures flagged (TPR)", caught, caught + missed))
    print(rate("clear rate, good answers passed (TNR)", cleared, cleared + false_alarm))
    print(rate("precision, flags that were real", caught, caught + false_alarm))
    for name, pair in (("missed", ("fail", "pass")), ("false alarms", ("pass", "fail"))):
        print(f"{name}: " + (", ".join(r["id"] for r in rows if (r["human"], r["judge"]) == pair) or "none"))


def cmd_compare(args):
    rows = read(args.file, ("id", "check", "before", "after"), ("before", "after"))
    unique(rows, "id", "check")
    checks = defaultdict(list)
    for row in rows:
        checks[row["check"]].append(row)
    for name, group in checks.items():
        fixed = [r["id"] for r in group if (r["before"], r["after"]) == ("fail", "pass")]
        broken = [r["id"] for r in group if (r["before"], r["after"]) == ("pass", "fail")]
        before, after = (sum(r[c] == "pass" for r in group) for c in ("before", "after"))
        print(f"{name}: {before}/{len(group)} -> {after}/{len(group)} passing, p = {mcnemar(len(fixed), len(broken)):.3f}")
        print(f"  fixed: {', '.join(fixed) or 'none'}\n  broken: {', '.join(broken) or 'none'}")
    print("Read every id listed above before you believe the numbers.")


def cmd_trials(args):
    if args.k < 1:
        die("--k must be at least 1")
    cases = defaultdict(list)
    for row in read(args.file, ("id", "outcome"), ("outcome",)):
        cases[row["id"]].append(row["outcome"] == "pass")
    short = [name for name, tries in cases.items() if len(tries) < args.k]
    if short:
        die(f"fewer than {args.k} trials for: {', '.join(short[:5])}")
    scores = [pass_at_k(sum(t), len(t), args.k) for t in cases.values()]
    print(f"cases: {len(cases)}")
    print(f"pass@{args.k}, at least one works: {sum(s[0] for s in scores) / len(scores):.0%}")
    print(f"pass^{args.k}, every one works: {sum(s[1] for s in scores) / len(scores):.0%}")
    print("unstable: " + (", ".join(n for n, t in cases.items() if 0 < sum(t) < len(t)) or "none"))


def cmd_gate(args):
    bars = {}
    for item in args.bar:
        name, _, value = item.rpartition("=")
        try:
            bars[name] = float(value)
        except ValueError:
            die(f"--bar wants check=0.95, got {item!r}")
        if not name or not 0 <= bars[name] <= 1:
            die(f"--bar wants check=0.95, got {item!r}")
    groups = defaultdict(list)
    for row in read(args.file, ("id", "check", "outcome"), ("outcome",)):
        groups[row["check"]].append(row["outcome"] == "pass")
    failed = False
    for name in sorted(set(groups) | set(bars)):
        results = groups.get(name, [])
        if name not in bars or not results:
            print(f"BLOCK {name}: {'no bar set' if results else 'no results'}")
            failed = True
            continue
        score = sum(results) / len(results)
        ok = score >= bars[name]
        failed |= not ok
        print(f"{'ok   ' if ok else 'BLOCK'} {name}: {sum(results)}/{len(results)} = {score:.1%}, bar {bars[name]:.1%}")
    sys.exit(1 if failed else 0)


def cmd_selftest(_args):
    def close(got, want, tolerance=0.005):
        assert abs(got - want) <= tolerance, f"got {got}, want {want}"

    both = [("p", "p")] * 81 + [("p", "f")] * 9 + [("f", "p")] * 9 + [("f", "f")]
    observed, chance, k = kappa(both)
    close(observed, 0.82), close(chance, 0.82), close(k, 0)
    close(kappa([("p", "p")] * 20 + [("p", "f")] * 5 + [("f", "p")] * 10 + [("f", "f")] * 15)[2], 0.4)
    assert kappa([("p", "p")] * 5)[2] is None
    low, high = wilson(9, 10)
    close(low, 0.596), close(high, 0.982)
    close(mcnemar(4, 0), 0.125, 1e-9), close(mcnemar(0, 0), 1, 1e-9), close(mcnemar(3, 3), 1, 1e-9)
    close(mcnemar(9, 1), 0.0215, 0.0001)
    at_least_one, every = pass_at_k(7500, 10000, 3)
    close(at_least_one, 0.984, 0.001), close(every, 0.422, 0.001)
    print("selftest ok")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, run in (("agree", cmd_agree), ("judge", cmd_judge), ("compare", cmd_compare),
                      ("trials", cmd_trials), ("gate", cmd_gate), ("selftest", cmd_selftest)):
        sub = commands.add_parser(name)
        sub.set_defaults(run=run)
        if name != "selftest":
            sub.add_argument("file")
        if name == "trials":
            sub.add_argument("--k", type=int, default=3)
        if name == "gate":
            sub.add_argument("--bar", action="append", required=True, metavar="CHECK=RATE")
    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
