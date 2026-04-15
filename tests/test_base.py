"""Tests for agents.base.Agent."""
from __future__ import annotations

from unittest.mock import MagicMock, call, patch

import pytest

from agents.base import Agent


@pytest.fixture(autouse=True)
def api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    """Inject a fake API key so Agent.__init__ doesn't raise KeyError."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key-unit-tests")


@pytest.fixture
def mock_anthropic() -> MagicMock:
    """Patch anthropic.Anthropic and return the mock instance."""
    with patch("agents.base.anthropic.Anthropic") as mock_cls:
        mock_instance = MagicMock()
        mock_cls.return_value = mock_instance
        yield mock_instance


def _text_block(text: str) -> MagicMock:
    block = MagicMock()
    block.type = "text"
    block.text = text
    return block


def _response(text: str) -> MagicMock:
    resp = MagicMock()
    resp.content = [_text_block(text)]
    return resp


class TestAgentInit:
    def test_default_model(self, mock_anthropic: MagicMock) -> None:
        assert Agent().model == "claude-opus-4-6"

    def test_default_max_tokens(self, mock_anthropic: MagicMock) -> None:
        assert Agent().max_tokens == 16_000

    def test_empty_history_on_init(self, mock_anthropic: MagicMock) -> None:
        assert Agent().messages == []

    def test_custom_system(self, mock_anthropic: MagicMock) -> None:
        agent = Agent(system="Be concise.")
        assert agent.system == "Be concise."


class TestAgentChat:
    def test_returns_text_reply(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("Bonjour!")
        assert Agent().chat("Say hello") == "Bonjour!"

    def test_appends_user_message(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("ok")
        agent = Agent()
        agent.chat("ping")
        assert agent.messages[0] == {"role": "user", "content": "ping"}

    def test_appends_assistant_message(self, mock_anthropic: MagicMock) -> None:
        resp = _response("pong")
        mock_anthropic.messages.create.return_value = resp
        agent = Agent()
        agent.chat("ping")
        assert agent.messages[1]["role"] == "assistant"
        assert agent.messages[1]["content"] == resp.content

    def test_history_grows_across_turns(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.side_effect = [
            _response("I am Claude."),
            _response("You said hi."),
        ]
        agent = Agent()
        agent.chat("Hi")
        agent.chat("What did I say?")
        # 2 user + 2 assistant = 4 entries
        assert len(agent.messages) == 4

    def test_second_call_includes_full_history(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.side_effect = [
            _response("Answer 1"),
            _response("Answer 2"),
        ]
        agent = Agent()
        agent.chat("Q1")
        agent.chat("Q2")
        second_call_kwargs = mock_anthropic.messages.create.call_args_list[1].kwargs
        assert len(second_call_kwargs["messages"]) == 3  # user, assistant, user

    def test_system_prompt_has_cache_control(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("ok")
        Agent().chat("hello")
        kwargs = mock_anthropic.messages.create.call_args.kwargs
        system_blocks = kwargs["system"]
        assert system_blocks[0]["cache_control"] == {"type": "ephemeral"}

    def test_adaptive_thinking_enabled(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("ok")
        Agent().chat("hello")
        kwargs = mock_anthropic.messages.create.call_args.kwargs
        assert kwargs["thinking"] == {"type": "adaptive"}

    def test_empty_content_returns_empty_string(self, mock_anthropic: MagicMock) -> None:
        resp = MagicMock()
        resp.content = []
        mock_anthropic.messages.create.return_value = resp
        assert Agent().chat("hello") == ""


class TestAgentReset:
    def test_reset_clears_messages(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("hi")
        agent = Agent()
        agent.chat("Hello")
        agent.reset()
        assert agent.messages == []

    def test_chat_after_reset_starts_fresh(self, mock_anthropic: MagicMock) -> None:
        mock_anthropic.messages.create.return_value = _response("ok")
        agent = Agent()
        agent.chat("first")
        agent.reset()
        agent.chat("second")
        # Only 1 user + 1 assistant message after reset
        assert len(agent.messages) == 2
