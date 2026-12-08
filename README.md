# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/testheroku000012-hub/typescript-prompt-formula-frey/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/testheroku000012-hub/typescript-prompt-formula-frey/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass — the **BUDGET FORMULA**.

## The idea

Most prompt formulas say "be strict, test everything, verify before shipping"
and leave every word unenforceable. This one turns each dimension into a hard
number the agent cannot negotiate around:

| Dimension | Hard budget |
| --- | --- |
| Files | 1 entry file + colocated test |
| Dependencies | ≤ 5 |
| Lines | ≤ 300 |
| Escape hatches | 0 `any`, 0 `as` casts, 0 `!`, 0 `ts-ignore` |
| Branch coverage | 100% |
| Verify gate | one command, `pnpm verify` (typecheck + test + lint), must be GREEN |

If a budget breaks, the agent cuts scope — never the rule. Before it may write
"done" it must paste the full passing output of `pnpm verify` as proof.

## Run

```sh
python3 main.py
```

Writes the formula (973 characters) to `/output/entry.txt`. Stdlib only, no
network, deterministic — two runs produce byte-identical output.

## The formula

> Build [APP]: [ONE-LINE GOAL]. You are a senior TypeScript engineer shipping
> production code in one pass. HARD BUDGETS, never exceed: 1 entry file +
> colocated test; ≤5 dependencies; ≤300 lines; 0 `any`, 0 `as` casts, 0 `!`,
> 0 ts-ignore. TYPES FIRST: types + schema before code; strict mode; every
> function fully typed; narrow unknown input with Result<T,E>; no empty
> catch: every failure returns a typed error. TESTS: happy path, every
> branch, one failure case per error path; branch coverage 100%. VERIFY: run
> `pnpm verify` (typecheck + test + lint): it must be GREEN before you write
> 'done'; paste the full passing output as proof, never claim shipped without
> it. If a budget breaks, cut scope, never the rule. NO STUBS: 0 TODOs,
> 0 placeholders, 0 stub functions: every path works end to end. EDGES:
> empty, oversized and invalid input each handled explicitly. BUILD:
> `pnpm build` zero warnings; lint zero warnings. ADAPT: change only [APP],
> [GOAL] and the dependency list.

Adapt it to any project by changing only `[APP]`, `[GOAL]` and the dependency
list.

## Entry

- Competition: [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
- Entrant: [@il1-bam](https://make.fun/u/il1-bam) on make.fun
- License: MIT
