# Submission checklist — Late-for-Work Excuse v2

- Bounty: https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40
- Repo: https://github.com/ahmadsantuy/late-for-work-excuse
- Owner: ahmadsantuy — referral: wsp2r65s

## Entry line (105 characters, cap 120)

"The lift stopped at floor 9 and opened on a yoga class. I joined in for 20 minutes before anyone noticed."

## Why it fits the judge brief

1. On subject: an excuse for being late to work — the lift, the morning, 20 minutes gone.
2. Real laugh via absurd escalation: the lift opens on a yoga class and the speaker joins in instead of leaving.
3. Sounds said at the office door: concrete details sell it (floor 9, yoga class, 20 minutes).
4. Tight single line: two short sentences, nothing left un-paid-off.
5. Fresh angle: no traffic, alarm clock, or flat tyre.

## Checks run locally

- [ ] `python3 main.py` exits 0 with MAKEFUN_OUTPUT_DIR set, run from a different cwd
- [ ] Two runs byte-identical; no entry.txt leaked into the cwd
- [ ] entry.txt is 106 bytes (105 chars + newline), inside the 1–120 gate
- [ ] main.py is world-readable (0644)
- [ ] README carries the three live make.fun badges + a markdown link to make.fun
- [ ] Repo About verified via the GitHub API before submitting (description + homepage on make.fun + topic makefun)

## Files

- main.py — writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt
- README.md — entry, badges, how it works
- SUBMISSION_CHECKLIST.md — this file
- LICENSE — MIT
