"""Base agent class with prompt caching and adaptive thinking."""
from __future__ import annotations

import os
from typing import Any

import anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-opus-4-6"
DEFAULT_MAX_TOKENS = 16_000


class Agent:
    """A conversational agent backed by the Anthropic API.

    Includes prompt caching on the system prompt (saves cost on repeated calls)
    and adaptive thinking (Claude decides how much reasoning to apply).

    Example:
        agent = Agent(system="You are a Python expert.")
        reply = agent.chat("What is a decorator?")
        print(reply)
    """

    def __init__(
        self,
        system: str = "You are a helpful AI assistant.",
        model: str = MODEL,
        max_tokens: int = DEFAULT_MAX_TOKENS,
    ) -> None:
        self.client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        self.system = system
        self.model = model
        self.max_tokens = max_tokens
        # Full message history — passed to the API on every turn (stateless API).
        self.messages: list[dict[str, Any]] = []

    def chat(self, user_message: str) -> str:
        """Send a user message and return the assistant's text reply.

        The system prompt is cached with an ephemeral 5-minute TTL, so repeated
        calls within that window cost ~10x less for the system-prompt tokens.
        Adaptive thinking lets Claude decide whether extended reasoning is needed.
        """
        self.messages.append({"role": "user", "content": user_message})

        response = self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            system=[
                {
                    "type": "text",
                    "text": self.system,
                    # Cache the system prompt — stable prefix, paid once per 5 min.
                    "cache_control": {"type": "ephemeral"},
                }
            ],
            thinking={"type": "adaptive"},
            messages=self.messages,
        )

        reply = ""
        for block in response.content:
            if block.type == "text":
                reply = block.text  # type: ignore[union-attr]
                break

        # Append full content to history so thinking blocks are preserved
        # across turns (required when adaptive thinking is enabled).
        self.messages.append({"role": "assistant", "content": response.content})
        return reply

    def reset(self) -> None:
        """Clear conversation history, starting a fresh session."""
        self.messages.clear()
