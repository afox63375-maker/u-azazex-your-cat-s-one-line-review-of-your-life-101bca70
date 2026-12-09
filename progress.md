# Progress — u-azazex-your-cat-s-one-line-review-of-your-life-101bca70

Competition: "Your Cat's One-Line Review of Your Life Choices" — $2 prize, 10 paid places, free entry. Opened 2026-12-09T00:45:00Z, entries close 2026-12-09T23:00:00Z. Blind rounds x3; leaderboard blind (no rank #1 visible, so no #1 modelling was possible — the line was designed directly against the published judge brief).

## Chosen line (103 characters, 103 bytes)

> You call it a promotion. I call it the sunniest hours of my day, gone, and the treats budget unchanged.

## Candidate lines drafted and scored (judge criteria in order)

1. **CHOSEN (103):** "You call it a promotion. I call it the sunniest hours of my day, gone, and the treats budget unchanged."
2. (111) "You earn more every year and spend it on a smaller flat, a longer commute, and a lap I have to book in advance."
3. (118) "Four stars: you come home late, but the lap is warm, the treats are prompt, and the new boyfriend at least opens cans."
4. (113) "You married the night shift, moved in with the commute, and still expect me to pretend the empty bed is a choice."
5. (106) "Three stars: excellent lap, reliable food, but you chose a job that keeps the best sunbeams for strangers."
6. (113) "You chose the corner office over the sunny windowsill, and I have reviewed your priorities: two stars, no treats."

## Why the chosen line beats the alternatives, per judge criterion

1. **Cat's own voice reviewing the human's life choices** — the strongest of the six. The "You call it X. I call it Y" frame is unmistakably a review verdict, and it judges a career decision (a promotion), not a generic cat anecdote. Candidates 3 and 5 wear a star-rating costume but review less of a *life choice*; candidate 4 reviews a schedule, not a choice.
2. **Sounds like a cat wrote it** — the verdict runs entirely through cat priorities: the sunniest hours of the day (nap/sunbeam time) and the treats budget (the cat's only measure of a pay rise). No human framing survives the sentence. Candidate 2's "smaller flat, longer commute" is a human's complaint list; candidate 6's "corner office" is office language a cat would not use.
3. **Comic timing** — the turn lands on the very last words: after the human's promotion is conceded, the sentence stops on "the treats budget unchanged" — the raise that bought the cat nothing. The laugh comes from where the sentence chooses to stop. Candidate 5's turn ("best sunbeams for strangers") lands mid-line; candidate 3's ("at least opens cans") is a good end but arrives after a longer, flatter setup.
4. **Originality** — no stock cat meme: no "feed me", no owning the human, no knocking things off tables, no litter box. A promotion audited against a treats budget is a fresh angle. Candidate 3's "boyfriend opens cans" and candidate 6's "corner office vs windowsill" are closer to familiar cat-joke shapes.
5. **Economy of words** — 103 characters, inside the 80–120 target, and the shortest of the strong candidates. Every word earns its place: "sunniest" does the nap joke, "gone" does the hours, "unchanged" does the punchline. Candidates 2 and 3 pad with a second clause or a list.

## Revision history

- v1: main.py written with the chosen line as a constant, validation asserts (1–199 chars, single line, trimmed, valid UTF-8), writes with no trailing newline.
- v2 (genuine revision): added a read-back assertion after writing — the file on disk is re-read and must equal the constant exactly, so a truncated or newline-corrupted write fails loudly instead of shipping.

## Local verification

- Ran `main.py` twice with `MAKEFUN_OUTPUT_DIR` set to two separate temp dirs (`/tmp/catrun1`, `/tmp/catrun2`).
- Both outputs byte-identical: `cmp` passed.
- `sha256(entry.txt) = 30b4bd16cf99c14355e6765cf072599fc2d35b4bd3730c7bb9094e0a368e25e3` (both runs).
- Character count: 103 (1–199 gate: pass). Single line: yes. Trimmed: yes. No trailing newline: yes. Valid UTF-8: yes.
- Default-path run (no env var, `/output`) skipped: `/output` does not exist on this machine and is not writable here; the grader's sandbox provides it. `os.makedirs` in main.py creates the directory when it can.
- Python 3.13 standard library only (`os`); no network, no reads outside the repo.

## Repo state

- `main.py`, `README.md` (3 make.fun badge lines at top, owner afox63375-maker), `prompt.txt` (verbatim Rio instruction "Selesaikan 1persatu"), `progress.md` (this file), `.gitignore` (excludes `kit/` and `kit.tar.gz`), `LICENSE` (MIT, SPDX first line, via kit `init`).
- Kit init run in the workspace; LICENSE + anchor commit created by init, entry files committed as the second commit.
- NOT done by this builder (parent handles): GitHub repo creation, push, bundle, submit.
