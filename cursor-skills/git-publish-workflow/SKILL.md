---
name: git-publish-workflow
description: Safely prepare, commit, and push project changes to GitHub after checking git status, diffs, secrets, ignored files, and commit message quality. Use when the user asks to commit, push, publish, or upload a project to GitHub.
---

# Git Publish Workflow

## Goal

Publish project changes to GitHub safely and only when the user explicitly requests commit or push.

## Safety Rules

- Never commit unless the user explicitly asks to commit.
- Never push unless the user explicitly asks to push.
- Never commit `.env`, API keys, tokens, credentials, `.venv/`, `venv/`, `__pycache__/`, local databases, vector stores, private uploads, or generated caches.
- Never run destructive git commands unless the user explicitly requests them.
- Never update git config.
- If secrets or private files are staged, stop and warn the user before continuing.

## Workflow

### Phase 1: Inspect

Run in parallel when possible:

```bash
git status
git diff
git diff --staged
git log -5 --oneline
```

Identify:

- new files
- modified files
- files that should not be committed
- whether `.gitignore` needs updates

### Phase 2: Prepare

1. Update `.gitignore` if needed.
2. Use `github-project-polisher` when README, `.env.example`, or repo structure need work.
3. Use `commit-message-writer` when the user needs a commit message.
4. Show the user what will be committed before `git add`.

### Phase 3: Commit

Only when the user explicitly asks to commit:

1. Stage only relevant files.
2. Use a concise, accurate commit message.
3. Commit with a HEREDOC-style message when supported.
4. Run `git status` after commit to verify success.

Example:

```bash
git add README.md cursor-skills/
git commit -m "Add Cursor skills and repository README"
git status
```

### Phase 4: Push

Only when the user explicitly asks to push:

1. Check whether a remote exists.
2. Push with `-u origin HEAD` if the branch is new.
3. Return the repository or branch URL when available.

Example:

```bash
git remote -v
git push -u origin HEAD
```

### Phase 5: Pull Request

Only when the user explicitly asks to create a PR:

1. Inspect branch status and commits since base branch.
2. Draft a short PR summary and test plan.
3. Create the PR with `gh pr create` when available.

## Pre-Commit Checklist

- [ ] No secrets in staged files
- [ ] No virtual environments or local caches staged
- [ ] `.gitignore` covers generated and private files
- [ ] Commit message matches the actual change
- [ ] User explicitly requested commit and/or push

## Output Format

When preparing a publish workflow, report:

```markdown
## Ready to publish

### Will commit
- file or folder

### Will not commit
- reason

### Suggested commit message
Add Cursor skills and repository README

### Next command
git add ...
```

If the user has not asked to commit or push yet, stop after preparation and wait for explicit approval.
