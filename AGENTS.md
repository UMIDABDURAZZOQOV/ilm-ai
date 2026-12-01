# ILM AI backend

## Matematika lessons

When asked to write or fix Matematika lessons, read and follow
`scripts/curriculum/mathematics/AGENTS.md`.

The rules for that work:
- Only create or edit files under `scripts/curriculum/mathematics/grade*/` and
  `scripts/curriculum/mathematics/PROGRESS.md`.
- Every lesson comes only from the school textbook, read through `tools/mathsrc.py`.
- A chapter is finished only when `tools/validate.py --fill-refs <file>` prints OK.
- Never push, merge, rebase or switch branches. Never print or read secrets or `.env` files.
