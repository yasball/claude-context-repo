# Agent instructions: <project name> context

This repository is the long-term memory of <project name>. Chats get compacted and forget; this repository must not.
The code lives in <link to the code repository>.

## Read first
- At the start of every session **and after every context compaction**, read `context/INDEX.md`, then the `day.md` of
  the latest days that matter for the task. A compaction summary does not replace reading.
- A newer decision overrides an older one.
- Before you write about a past decision, open the `day.md` it comes from. Do not rely on memory.

## Write last
- One folder per day: `context/YYYY/MM/YYYY-MM-DD/`. It holds `day.md` and, when needed, `chat/`, `meetings/`, `docs/`.
- `day.md` follows `context/day-template.md`. Write it in <language>.
- Add or update the day's line in `context/INDEX.md`: newest first, one line per day, 200 characters at most.
- Keep raw material raw. Put your reading of it in `day.md` and mark guesses as guesses.
- If a date, number, name or version is missing, write `UNKNOWN`. Never fill it in.
- If you add something later than the day it happened, mark it "added on YYYY-MM-DD".

## Never store
- Passwords, keys, tokens, `.env` files, bank or payment details.
- Personal data of other people beyond what the work needs.
- Anything <owner> asks to keep out.

Nothing from this repository goes into the code repository: no chats, transcripts, names or links to this repository.

## Git
- Work on `main`. Commit messages are short and imperative: "Add context for 2026-03-05".
- Before you push: run `python3 scripts/check.py`, then pull with rebase. Never force-push.
- Your clone may be shallow. Before you say that a commit does not exist, run `git rev-parse --is-shallow-repository`.
