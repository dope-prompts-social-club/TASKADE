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

## Tech Stack

| Concern | Choice |
|---|---|
| Language | Python 3.11+ |
| AI SDK | `anthropic` ≥ 0.92.0 |
| Env vars | `python-dotenv` via `.env` |
| Package manager | `uv` (recommended) or `pip` |
| Linting / formatting | `ruff` |
| Type checking | `mypy` |
| Testing | `pytest` + `pytest-asyncio` |
| Pre-commit hooks | `pre-commit` (ruff + mypy) |

### Directory layout

```
TASKADE/
├── agents/
│   ├── __init__.py      # exports Agent
│   └── base.py          # Agent class — prompt caching + adaptive thinking
├── examples/
│   └── simple_agent.py  # tool-use demo with @beta_tool runner
├── tests/
│   └── test_base.py     # unit tests (mocked API client)
├── .env.example         # copy to .env, fill in ANTHROPIC_API_KEY
├── .gitignore
├── .pre-commit-config.yaml
└── pyproject.toml       # deps + ruff / mypy / pytest config
```

### Setup

```sh
cp .env.example .env          # add your ANTHROPIC_API_KEY

# uv (recommended — fast, no separate venv step)
uv sync --dev

# or pip
pip install -e ".[dev]"

# optional: install git hooks
pre-commit install
```

### Daily commands

```sh
pytest                        # run tests
ruff check --fix . && ruff format .   # lint + format
mypy agents examples tests    # type-check
python examples/simple_agent.py       # run the demo
```

### Key conventions

- Use `claude-opus-4-6` as the default model
- Enable `thinking={"type": "adaptive"}` for non-trivial tasks
- Cache system prompts with `cache_control: {"type": "ephemeral"}` to reduce costs
- Use the `@beta_tool` decorator and `client.beta.messages.tool_runner()` for tool use
- Never hard-code `ANTHROPIC_API_KEY` — read from `os.environ` after `load_dotenv()`

---

## Key Decisions Log

| Date | Decision | Rationale |
|------|----------|-----------|
| 2025-10-25 | Repository created under Apache 2.0 | Open-source friendly license |
| 2025-10-25 | `agent.md` added for Jules | Initial AI-agent guidance |
| 2026-04-14 | `CLAUDE.md` added | Unified AI-assistant reference; supersedes `agent.md` |
| 2026-04-15 | Python agent workspace scaffolded | Anthropic SDK, ruff, mypy, pytest, pre-commit |
