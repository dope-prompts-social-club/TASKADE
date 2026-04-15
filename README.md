# TASKADE

A local Python agent development workspace built on the [Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python).

## Setup

**1. Copy the environment template and add your API key:**

```sh
cp .env.example .env
# edit .env and set ANTHROPIC_API_KEY=sk-ant-...
```

**2. Install dependencies:**

```sh
# uv (recommended)
uv sync --dev

# or pip
pip install -e ".[dev]"
```

**3. (Optional) Install pre-commit hooks:**

```sh
pre-commit install
```

## Usage

### Run the example agent

```sh
python examples/simple_agent.py
```

### Use the base `Agent` class in your own scripts

```python
from agents.base import Agent

agent = Agent(system="You are a Python expert. Be concise.")
reply = agent.chat("What is a context manager?")
print(reply)

# Continue the conversation
reply = agent.chat("Show me an example.")
print(reply)

# Start fresh
agent.reset()
```

### Run tests

```sh
pytest
```

### Lint, format, and type-check

```sh
ruff check --fix .
ruff format .
mypy agents examples tests
```

## Project layout

```
agents/          Base Agent class (prompt caching + adaptive thinking)
examples/        Runnable demo scripts
tests/           Unit tests (mocked Anthropic client)
pyproject.toml   Project config, deps, and tool settings
.env.example     Environment variable template
```

## Key patterns

| Pattern | Where |
|---|---|
| Prompt caching (system prompt) | `agents/base.py` |
| Adaptive thinking | `agents/base.py` + `examples/simple_agent.py` |
| Tool use with `@beta_tool` | `examples/simple_agent.py` |
| Safe math eval via `ast` | `examples/simple_agent.py` |
| Mocking the API client in tests | `tests/test_base.py` |
