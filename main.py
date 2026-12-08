#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula -- the text a developer pastes to an AI
coding agent to produce a clean, zero-bug TypeScript app in a single pass --
to /output/entry.txt.

Angle: BUDGET FORMULA. Every dimension of the build carries a hard number
(file budget, dependency budget, line budget, 0 escape hatches, 100% branch
coverage) and a single verify command, `pnpm verify`, that must be green
before the agent may say "done".

Stdlib only. No network. Deterministic: the same input always yields the
same bytes.
"""

import os

FORMULA = """Build [APP]: [ONE-LINE GOAL]. You are a senior TypeScript engineer shipping production code in one pass. HARD BUDGETS, never exceed: 1 entry file + colocated test; \u22645 dependencies; \u2264300 lines; 0 `any`, 0 `as` casts, 0 `!`, 0 ts-ignore. TYPES FIRST: types + schema before code; strict mode; every function fully typed; narrow unknown input with Result<T,E>; no empty catch: every failure returns a typed error. TESTS: happy path, every branch, one failure case per error path; branch coverage 100%. VERIFY: run `pnpm verify` (typecheck + test + lint): it must be GREEN before you write 'done'; paste the full passing output as proof, never claim shipped without it. If a budget breaks, cut scope, never the rule. NO STUBS: 0 TODOs, 0 placeholders, 0 stub functions: every path works end to end. EDGES: empty, oversized and invalid input each handled explicitly. BUILD: `pnpm build` zero warnings; lint zero warnings. ADAPT: change only [APP], [GOAL] and the dependency list."""


def main() -> int:
    """Write FORMULA to /output/entry.txt, exactly, no trailing newline."""
    text = FORMULA
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"formula length {len(text)} outside 1..1000 chars")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
