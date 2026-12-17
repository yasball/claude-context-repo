# Unabridged Context Repo

**English** · [Русский](README.ru.md) · [Қазақша](README.kk.md)

A shared diary for your AI sessions: one private Git repository that every session reads first and writes to last. *Unabridged* means not shortened: nothing important is lost to a summary.

## The problem

You work on one project in many AI chats. Two things go wrong:

1. **A long chat gets compacted.** The session keeps a summary and loses the details: the exact words of a client, the reason you changed your mind.
2. **Sessions do not see each other.** One writes code, one sums up a call, one fixes the server. The only place where it all meets is your head.

Built-in memory helps with short notes, such as your stack and your habits. It is not made for an hour-long call or a month of decisions.

## The idea

Keep a second repository next to the code. The code repository answers "what does it do". The context repository answers "why is it like this, and what did we promise".

```
my-project-context/
  AGENTS.md                     rules for the AI
  CLAUDE.md                     one line that loads AGENTS.md in Claude Code
  context/
    INDEX.md                    one line per day, newest first
    2026/03/2026-03-05/
      day.md                    what was discussed, decided and left open
      chat/  meetings/  docs/   raw material, as it was
  scripts/check.py              finds a bloated index and lost days
```

And one habit: **read first, write last.**

## Start with one prompt

Copy the text of [`prompts/start.en.md`](prompts/start.en.md) into Claude or ChatGPT. The chat reads this template, asks you a few questions, then creates a new context repository or fills the one you have. If it cannot write to your Git, it gives you ready files and commands.

Other languages: [Русский](prompts/start.ru.md), [Қазақша](prompts/start.kk.md). The chat will talk and keep the diary in that language.

## Or do it by hand in one evening

1. Create a **private** repository, for example `my-project-context`.
2. Copy the contents of [`template/`](template) into it:

   ```bash
   git clone https://github.com/yasball/unabridged-context-repo
   git clone https://github.com/YOU/my-project-context
   cp -r unabridged-context-repo/template/. my-project-context/
   ```

3. Open `AGENTS.md` and replace everything in `<angle brackets>`.
4. Give your AI sessions access to both repositories: the code and the context. If you use a Claude project, paste `project-instructions.md` into its instructions.
5. Say: "Read the context repository and write down what we did today."

Commit and push. The next session starts from there.

Want to see it filled in? Look at the example, a made-up project with two days: [English](example/en), [Русский](example/ru), [Қазақша](example/kk).

## What to store

| Store | Do not store |
|---|---|
| Decisions and the reasons for them | Passwords, keys, tokens, `.env` files |
| Call notes and transcripts | Bank and payment details |
| Chats that contain a promise | Other people's personal data you do not need |
| Open questions | The code itself |

A secret stays in Git history even after you delete the file, so it must never get in. If one does, replace the secret first.

## What we learned the hard way

This template comes from real work. On one product, the context repository got 676 commits in 23 days, and Claude made 97% of them. Then three sessions from different projects were asked to criticise the system. They found real problems:

- **A rule that nobody checks gets forgotten.** A session kept working from its summary after compaction and did not read the repository again. The rule now says: read at the start *and* after every compaction.
- **The index grows into a wall of text.** Ours reached 32 KB. The rule is now one line per day, 200 characters at most, and `scripts/check.py` checks it.
- **Guesses turn into facts.** If something is unknown, write `UNKNOWN`. Mark guesses as guesses.
- **A small task does not need this.** One short session works fine without it. It pays off when you have many sessions and a long project.

## Questions

**Is this only for Claude?** No. It is Markdown and Git. `AGENTS.md` is a common file name for agent rules, and you can ask any tool that reads files to open it.

**Why not a wiki or Notion?** You can use them. Git gives you history, works offline, and the AI can read and write it with no extra setup.

**Why a separate repository?** Code often has other readers: colleagues, a client, the public. Calls and private chats should not reach them.

**Two sessions write at once?** Pull with rebase before you push, never force-push. One folder per day keeps conflicts rare.

## License

[MIT](LICENSE). Made by [Yesbol Sariyev](https://github.com/yasball) together with Claude. This is an independent project, not an Anthropic product.
