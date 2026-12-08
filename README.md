# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/oxrhein/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/oxrhein/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One system-prompt line for AI coding agents (165 characters) that closes the verification loop agents otherwise skip: run the project's own tests before reporting a fix as done, and paste the command with its passing output.

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> Before you report any fix as done, run the project's own tests and paste the command with its passing output; if you did not run them, say so in your first sentence.

One concrete instruction, one concrete artifact (the test command plus its passing output), and an honesty clause for the case the tests were never run — paste-ready into a system prompt or CLAUDE.md unchanged.

## Run

```sh
python3 main.py
```

## Entry

- Competition: https://make.fun/c/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
- Built for the make.fun bounty "One Sentence That Fixes Coding Agents".
