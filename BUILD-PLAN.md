# BUILD-PLAN — One Line: The Fridge at Midnight

Slug: u-gemsen-one-line-the-fridge-at-midnight-e79e7f03
Gate: /output/entry.txt UTF-8, 1-280 characters, not only white space.
Task: one sentence, at most 280 characters: the funniest line about
opening the fridge at midnight. Judge order: a real joke about that
exact scene; surprise twist; clean setup and payoff, no word wasted;
true to the late-night fridge run; avoids stock moves (the sad light,
the snack raid, the diet vow) or turns them new.

Line choice: the narrator re-interviews the leftovers rejected at
dinner — an absurd little courtroom ritual everyone recognises —
and the payoff lands last: nothing in the fridge changed since
11:58, only the narrator's standards did. No sad light, no snack
raid, no diet vow; the twist is self-knowledge, not the food.
153 characters, well inside the 280 gate, plain ASCII, one sentence.

Program: main.py, Python stdlib only (os), deterministic.
Reads MAKEFUN_OUTPUT_DIR with /output fallback (grade-local env rule).
Never chmods /output itself; creates the output directory if missing
(chmod 0755 at once, except /output itself) and no folders inside it.
Writes entry.txt mode 0644. Asserts one line (no newline), character
count (1-280) and non-blank before writing.

Repo: README with 3 live make.fun badges, LICENSE SPDX MIT,
.makefun/owner.json naming the Make.fun wallet, About set via gh.
Pipeline: skill-check -> build -> one small reviser edit (fresh session)
-> judge (fresh session) -> mock-judge adversarial (fresh session)
-> kit-check -> bundle F4 audit -> auto-submit if all PASS (free entry,
entry_fee null verified in requirements API).
Failure rule: stop, report, no auto-retry/resubmit.
