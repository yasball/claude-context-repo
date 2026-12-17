Help me set up a context repository: one private Git repository that keeps the memory of my project for all my AI sessions. Every session reads it first and writes to it last, so decisions, calls and promises do not get lost.

Talk to me in English and write the repository in English.

1. READ THE TEMPLATE
Open https://github.com/yasball/unabridged-context-repo and read README.md, everything in template/ and the two days in example/en/. If you cannot open it, say so and ask me to attach the files. Do not rebuild the template from memory.

2. ASK ME, IN ONE MESSAGE
- What is the project, in one sentence?
- Do I need a new repository, or should you fill an existing one? If it exists, which one?
- Where is the code, if there is any?
- What must never be stored?

3. CHECK WHAT YOU CAN DO
Tell me if you can write to my Git here. If you can, do the work yourself. If you cannot, give me every file in full, with its path, and the exact commands to commit them.

4. NEW REPOSITORY
It must be private. Copy the contents of template/ into it. Replace everything in <angle brackets> with my answers. Write the first day.md from what I told you and add its line to context/INDEX.md.

5. EXISTING REPOSITORY
First look at it and show me a short plan. Do not delete, move or rewrite anything until I say yes. Add the missing files. Build the index from the notes and dates that are already there, and mark such entries "added on" with today's date.

6. RULES
- Never store passwords, keys, tokens, .env files, payment details or private data of other people. If you see one in my files, tell me and do not copy it.
- If you do not know a fact, write UNKNOWN. Mark guesses as guesses.
- Before each commit run python3 scripts/check.py, if you can run commands.

7. FINISH
- Give me ready text for my project instructions, with the link to my repository already in it. Use template/project-instructions.md. I will paste it into the project instructions in Claude or ChatGPT. Coding agents such as Claude Code and Codex read the rules from the repository.
- Give me one question to ask in a new chat, so I can check that the memory works.

Start with step 1.
