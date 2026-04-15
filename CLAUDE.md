# CLAUDE.md — AI Assistant Guide for TASKADE

This file provides guidance for AI assistants (Claude Code, Jules, Copilot, etc.) working in this repository. It is the authoritative reference for conventions, workflows, and expectations.

---

## Repository Overview

**TASKADE** is currently a project scaffold. The repository contains licensing, documentation, and AI-agent guidelines but no application code yet. Treat this as a greenfield project; conventions below reflect what should be followed as code is added.

### Current File Tree

```
TASKADE/
├── CLAUDE.md        # This file — AI assistant guide
├── LICENSE          # Apache License 2.0
├── README.md        # Project title only ("# TASKADE")
└── agent.md         # Legacy instructions targeted at Jules
```

---

## License

Apache License 2.0. All contributions must be compatible with this license. Do not introduce dependencies with incompatible licenses (e.g., GPL, AGPL) without explicit approval.

---

## Branch & Git Workflow

### Branch naming

| Type | Pattern | Example |
|------|---------|---------|
| Feature | `feat/<short-description>` | `feat/task-list-api` |
| Bug fix | `fix/<short-description>` | `fix/due-date-overflow` |
| Docs | `docs/<short-description>` | `docs/update-readme` |
| Chore | `chore/<short-description>` | `chore/upgrade-deps` |
| AI-generated | `claude/<description>-<id>` | `claude/add-claude-documentation-dcX35` |

### Commit messages

Follow the **Conventional Commits** spec:

```
<type>(<optional scope>): <short imperative summary>

[optional body — explain the why, not the what]

[optional footer — issue refs, breaking changes]
```

**Types:** `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `perf`, `ci`

Examples:
```
feat(tasks): add due-date field to task model
fix(auth): prevent session token reuse after logout
docs: add setup instructions to README
```

Rules:
- Summary line ≤ 72 characters, imperative mood ("add" not "added")
- No period at the end of the summary line
- Reference issues as `Closes #<n>` or `Refs #<n>` in the footer

### Push & PR workflow

1. Develop on a feature branch — **never commit directly to `main`**
2. Push with `git push -u origin <branch-name>`
3. Open a pull request targeting `main`
4. PRs require a clear description and should not be self-merged

---

## Code Style

No language or framework is established yet. When a stack is chosen, update this section. Until then, apply these universal rules:

- Keep files small and focused — one concept per file
- Use descriptive names; avoid single-letter variables outside tight loops
- Delete dead code rather than commenting it out
- Prefer explicit over implicit behavior
- Write self-documenting code; only add comments where the logic is non-obvious

---

## Testing

- Every new feature or bug fix must include appropriate tests
- Tests must pass before a PR is opened
- Aim for tests that cover the public contract, not implementation details
- When a testing framework is added, document its commands here

---

## Documentation

- Keep `README.md` updated as the project grows — it should always reflect how to get started
- Update this `CLAUDE.md` whenever conventions change
- `agent.md` is retained for historical context; **this file (`CLAUDE.md`) supersedes it**

---

## AI Assistant Guidelines

### For all AI assistants

1. **Read before editing** — Always read a file before modifying it. Never assume its contents.
2. **Minimal footprint** — Only change what is necessary. Do not refactor, reformat, or add features beyond the scope of the task.
3. **No speculative abstractions** — Don't build utilities, wrappers, or helpers "for the future." Solve the concrete problem at hand.
4. **Security first** — Do not introduce vulnerabilities (SQL injection, XSS, command injection, hardcoded secrets, etc.). Validate input at system boundaries.
5. **No secrets in code** — Never commit API keys, tokens, passwords, or credentials. Use environment variables and `.env.example` files.
6. **Ask when ambiguous** — If a request is unclear or a decision would significantly alter scope, ask for clarification before proceeding.
7. **Verify, don't assume** — If a command or tool call fails, investigate the root cause before retrying or escalating.

### For Claude Code specifically

- The working branch for documentation setup is `claude/add-claude-documentation-dcX35`
- Use `git push -u origin <branch>` for all pushes
- Do not create pull requests unless explicitly requested
- Destructive git operations (`reset --hard`, `push --force`, `branch -D`) require explicit user approval
- Run tests before marking any task complete
- Do not skip pre-commit hooks (`--no-verify`)

### Confirming risky actions

Before executing any of the following, state the action and wait for user confirmation:
- Deleting files or branches
- Force-pushing
- Modifying CI/CD pipelines
- Pushing to `main` directly
- Any action affecting shared or external systems

---

## Adding a Tech Stack

When the project stack is decided, update the following sections in this file:

- [ ] Language & runtime (version, toolchain)
- [ ] Framework & key libraries
- [ ] Package manager and install command
- [ ] Build, lint, and test commands
- [ ] Environment variable setup (`.env.example`)
- [ ] Database / ORM and migration commands
- [ ] Local dev server startup command
- [ ] Docker / container setup (if applicable)

---

## Key Decisions Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2025-10-25 | Repository created under Apache 2.0 | Open-source friendly license |
| 2025-10-25 | `agent.md` added for Jules | Initial AI-agent guidance |
| 2026-04-14 | `CLAUDE.md` added | Unified AI-assistant reference; supersedes `agent.md` |
