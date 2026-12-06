# The Friday Ship Lie-Off — Make Fun entry (Akun 1, @walta-exchange)

**Entry (112 characters, one line):**

> 4:47 PM Friday. I renamed the branch "hotfix-final-FINAL-v3" and told myself the rename counts as a code review.

## How it was chosen

Formula juara (from rank 1–2 of the finished AI Excuse bounty and Big Laugh):
2–3 short staccato sentences + dialogue in quotes + hyper-specific
numbers + punch in the final clause.

### Candidates scored against the 5 judge criteria (1–10 each)

| Candidate | On-topic | Funny | Convincing | Fresh | Tight | Total |
|---|---|---|---|---|---|---|
| **A1-1 (chosen)** — 4:47 PM Friday. I renamed the branch "hotfix-final-FINAL-v3" and told myself the rename counts as a code review. (112 chr) | 9 | 8 | 9 | 9 | 9 | **44** |
| A1-2 — I read the diff twice, both times in the elevator, then hit deploy and said out loud: "Friday can't hurt us if we ship fast enough." (132 chr) | 9 | 8 | 7 | 7 | 7 | 38 |
| A1-3 — The tests passed on my laptop at 4:58. That's three whole minutes before the weekend. Ship it. (94 chr) | 9 | 7 | 8 | 5 | 8 | 37 |
| A1-4 — I merged at 5:02, closed 14 tabs, and whispered to the pager: "You won't ring. We're friends now." (98 chr) | 9 | 8 | 7 | 8 | 8 | 40 |

A1-1 wins: the lie is renaming a branch and calling it a review —
a fresh angle outside off-by-one / works-on-my-machine, with a
hyper-specific time (4:47 PM) and branch name, and the punch lands
in the final clause ("the rename counts as a code review").

### Similarity (difflib SequenceMatcher, lower = more distinct)

| Compared against | Ratio |
|---|---|
| Excuse R1 (91 chr, 790.910) | 0.286 |
| Excuse R2 (129 chr, 767.884) | 0.158 |
| Big Laugh R1 ("The money is NOT in the mattress, Gerald.") | 0.222 |
| Big Laugh R2 ("any questions?") | 0.095 |
| Field entry: "The last three Friday deploys were fine..." | 0.293 |
| Field entry: "4:52 Friday self-exemption..." (AGENTS.md) | 0.280 |
| Field entry: "The automated alert channel is muted..." | 0.264 |
| Field entry: "4:59 Friday: feature flag as rollback, pager handed to Priya" | 0.244 |
| Akun 2 entry for this bounty | 0.371 |

Max similarity vs winner texts 0.286, vs field entries 0.293 —
clearly distinct from every known text.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes entry.txt (1 line, 112 chars)
```

Python standard library only. `main.py` writes directly to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with
`open()` and `os.chmod(path, 0o644)` — no temp file + rename.
