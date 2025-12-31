"""Anthropic API client for Claude integration."""

from __future__ import annotations

import os
import sublime
from typing import Dict, List, Optional, Callable, Any
import json


class ClaudeAPIClient:
    """Client for interacting with Anthropic's Claude API."""

    def __init__(self):
        self.api_key = self._get_api_key()
        self.base_url = "https://api.anthropic.com/v1"
        self.default_model = "claude-sonnet-4-5-20250929"
        self.default_max_tokens = 4096

    def _get_api_key(self) -> Optional[str]:
        """Get API key from environment or settings."""
        # Try environment variable first
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if api_key:
            return api_key

        # Try settings
        settings = sublime.load_settings("Claude.sublime-settings")
        api_key = settings.get("api_key")
        if api_key:
            return api_key

        return None

    def _get_settings(self) -> Dict[str, Any]:
        """Get current settings."""
        settings = sublime.load_settings("Claude.sublime-settings")
        return {
            "model": settings.get("model", self.default_model),
            "max_tokens": settings.get("max_tokens", self.default_max_tokens),
            "temperature": settings.get("temperature", 0.7),
        }

    def send_message(
        self,
        messages: List[Dict[str, str]],
        system_prompt: Optional[str] = None,
        on_done: Optional[Callable] = None,
        on_error: Optional[Callable] = None,
    ) -> None:
        """
        Send a message to Claude API.

        Args:
            messages: List of message dicts with 'role' and 'content'
            system_prompt: Optional system prompt
            on_done: Callback for successful response
            on_error: Callback for errors
        """
        if not self.api_key:
            error_msg = "ANTHROPIC_API_KEY not set. Please configure your API key."
            if on_error:
                on_error(error_msg)
            else:
                sublime.error_message(error_msg)
            return

        settings = self._get_settings()

        # Prepare request body
        body = {
            "model": settings["model"],
            "max_tokens": settings["max_tokens"],
            "messages": messages,
        }

        if system_prompt:
            body["system"] = system_prompt

        if settings.get("temperature") is not None:
            body["temperature"] = settings["temperature"]

        # Use urllib for HTTP request (avoiding external dependencies)
        import urllib.request
        import urllib.error

        try:
            request = urllib.request.Request(
                f"{self.base_url}/messages",
                data=json.dumps(body).encode('utf-8'),
                headers={
                    "Content-Type": "application/json",
                    "x-api-key": self.api_key,
                    "anthropic-version": "2023-06-01",
                },
                method="POST",
            )

            # Run in thread to avoid blocking UI
            def make_request():
                try:
                    with urllib.request.urlopen(request, timeout=60) as response:
                        result = json.loads(response.read().decode('utf-8'))
                        if on_done:
                            sublime.set_timeout(lambda: on_done(result), 0)
                except urllib.error.HTTPError as e:
                    error_body = e.read().decode('utf-8')
                    error_msg = f"API Error ({e.code}): {error_body}"
                    if on_error:
                        sublime.set_timeout(lambda: on_error(error_msg), 0)
                    else:
                        sublime.set_timeout(lambda: sublime.error_message(error_msg), 0)
                except Exception as e:
                    error_msg = f"Request failed: {str(e)}"
                    if on_error:
                        sublime.set_timeout(lambda: on_error(error_msg), 0)
                    else:
                        sublime.set_timeout(lambda: sublime.error_message(error_msg), 0)

            import threading
            thread = threading.Thread(target=make_request)
            thread.daemon = True
            thread.start()

        except Exception as e:
            error_msg = f"Failed to send request: {str(e)}"
            if on_error:
                on_error(error_msg)
            else:
                sublime.error_message(error_msg)

    def explain_code(self, code: str, on_done: Callable, on_error: Optional[Callable] = None) -> None:
        """Explain the given code."""
        messages = [{
            "role": "user",
            "content": f"Please explain this code concisely:\n\n```\n{code}\n```"
        }]
        self.send_message(messages, on_done=on_done, on_error=on_error)

    def refactor_code(self, code: str, on_done: Callable, on_error: Optional[Callable] = None) -> None:
        """Suggest refactoring for the given code."""
        system_prompt = "You are a code refactoring expert. Provide specific, actionable refactoring suggestions."
        messages = [{
            "role": "user",
            "content": f"Please suggest how to refactor this code:\n\n```\n{code}\n```"
        }]
        self.send_message(messages, system_prompt=system_prompt, on_done=on_done, on_error=on_error)

    def review_code(self, code: str, on_done: Callable, on_error: Optional[Callable] = None) -> None:
        """Review the given code."""
        system_prompt = "You are a code reviewer. Identify potential issues, bugs, and improvements."
        messages = [{
            "role": "user",
            "content": f"Please review this code:\n\n```\n{code}\n```"
        }]
        self.send_message(messages, system_prompt=system_prompt, on_done=on_done, on_error=on_error)

    def generate_tests(self, code: str, on_done: Callable, on_error: Optional[Callable] = None) -> None:
        """Generate tests for the given code."""
        system_prompt = "You are a test generation expert. Generate comprehensive unit tests."
        messages = [{
            "role": "user",
            "content": f"Please generate unit tests for this code:\n\n```\n{code}\n```"
        }]
        self.send_message(messages, system_prompt=system_prompt, on_done=on_done, on_error=on_error)

    def generate_docstring(self, code: str, on_done: Callable, on_error: Optional[Callable] = None) -> None:
        """Generate docstring for the given code."""
        messages = [{
            "role": "user",
            "content": f"Please generate a docstring for this code:\n\n```\n{code}\n```\n\nProvide only the docstring, no other text."
        }]
        self.send_message(messages, on_done=on_done, on_error=on_error)


# Global client instance
_client: Optional[ClaudeAPIClient] = None


def get_client() -> ClaudeAPIClient:
    """Get or create the global API client instance."""
    global _client
    if _client is None:
        _client = ClaudeAPIClient()
    return _client
