"""Claude AI Plugin for Sublime Text."""

from __future__ import annotations

from .commands import (
    ClaudeExplainCodeCommand,
    ClaudeRefactorCodeCommand,
    ClaudeReviewCodeCommand,
    ClaudeGenerateTestsCommand,
    ClaudeGenerateDocstringCommand,
    ClaudeAskCommand,
    ClaudeConfigureApiKeyCommand,
)

__all__ = (
    # ST: core
    "plugin_loaded",
    "plugin_unloaded",
    # ST: commands
    "ClaudeExplainCodeCommand",
    "ClaudeRefactorCodeCommand",
    "ClaudeReviewCodeCommand",
    "ClaudeGenerateTestsCommand",
    "ClaudeGenerateDocstringCommand",
    "ClaudeAskCommand",
    "ClaudeConfigureApiKeyCommand",
)


def plugin_loaded() -> None:
    """Executed when this plugin is loaded."""
    print("Claude AI Plugin loaded")


def plugin_unloaded() -> None:
    """Executed when this plugin is unloaded."""
    print("Claude AI Plugin unloaded")
