# ILM AI backend — math content worktree

This worktree is only for writing **Matematika** lessons.

Before doing anything, read and follow `scripts/curriculum/mathematics/AGENTS.md`.

Hard limits:
- Only create or edit files under `scripts/curriculum/mathematics/grade*/` (grade5, grade6, grade7, ...) and
  `scripts/curriculum/mathematics/PROGRESS.md`.
- Every lesson comes only from the school textbook, through `tools/mathsrc.py`.
- A chapter is finished only when `tools/validate.py --fill-refs <file>` prints OK.
- Commit on the current branch. Never push, merge, rebase or switch branches.
- Never print or read secrets, `.env` files or anything outside this repository, except the
  textbook PDFs through `mathsrc.py`.
