"""Example: tool-use agent with the beta tool runner.

Demonstrates:
  - Defining tools with the @beta_tool decorator
  - Running the agentic loop via client.beta.messages.tool_runner()
  - Prompt caching on the system prompt
  - Adaptive thinking

Run:
    python examples/simple_agent.py
"""
from __future__ import annotations

import ast
import operator
import os
from datetime import datetime, timezone
from typing import Union

import anthropic
from anthropic import beta_tool
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# ---------------------------------------------------------------------------
# Tool definitions
# ---------------------------------------------------------------------------

@beta_tool
def get_current_time() -> str:
    """Return the current UTC date and time in ISO 8601 format."""
    return datetime.now(tz=timezone.utc).isoformat()


@beta_tool
def calculate(expression: str) -> str:
    """Safely evaluate a mathematical expression.

    Supports +, -, *, /, ** and parentheses.

    Args:
        expression: A mathematical expression, e.g. '(3 + 4) * 2' or '10 / 3'.
    """
    _OPS: dict[type, object] = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
    }

    def _eval(node: ast.expr) -> Union[int, float]:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_eval(node.left), _eval(node.right))  # type: ignore[operator]
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_eval(node.operand))  # type: ignore[operator]
        raise ValueError(f"Unsupported expression: {ast.dump(node)}")

    try:
        tree = ast.parse(expression.strip(), mode="eval")
        result = _eval(tree.body)
        return str(result)
    except ZeroDivisionError:
        return "Error: division by zero"
    except Exception as exc:
        return f"Error: {exc}"


# ---------------------------------------------------------------------------
# Run the agent
# ---------------------------------------------------------------------------

SYSTEM_PROMPT = """\
You are a helpful assistant. You have two tools available:
  - get_current_time: returns the current UTC time
  - calculate: evaluates a mathematical expression

Use them when the user's question calls for it. Be concise.
"""

USER_MESSAGE = (
    "What is the current time? "
    "Also, what is (123 * 456) + (789 / 3)?"
)


def main() -> None:
    print(f"User: {USER_MESSAGE}\n")

    runner = client.beta.messages.tool_runner(
        model="claude-opus-4-6",
        max_tokens=16_000,
        tools=[get_current_time, calculate],
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                # Cache the system prompt — saves cost on repeated calls.
                "cache_control": {"type": "ephemeral"},
            }
        ],
        thinking={"type": "adaptive"},
        messages=[{"role": "user", "content": USER_MESSAGE}],
    )

    print("Assistant:", end=" ", flush=True)
    for message in runner:
        for block in message.content:
            if block.type == "text":
                print(block.text, end="", flush=True)  # type: ignore[union-attr]
    print()


if __name__ == "__main__":
    main()
