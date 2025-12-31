"""Claude AI commands for Sublime Text."""

from __future__ import annotations

import sublime
import sublime_plugin
from .api_client import get_client


class ClaudeExplainCodeCommand(sublime_plugin.TextCommand):
    """Explain selected code using Claude."""

    def run(self, edit):
        # Get selected text or entire file
        selection = self.view.sel()[0]
        if selection.empty():
            # No selection, use entire file
            region = sublime.Region(0, self.view.size())
            code = self.view.substr(region)
        else:
            code = self.view.substr(selection)

        if not code.strip():
            sublime.status_message("No code to explain")
            return

        sublime.status_message("Asking Claude to explain...")

        client = get_client()
        client.explain_code(
            code,
            on_done=lambda result: self._show_result(result, "Explanation"),
            on_error=lambda error: self._show_error(error)
        )

    def _show_result(self, result, title):
        """Show Claude's response in a new view."""
        content = result.get("content", [])
        if content and len(content) > 0:
            text = content[0].get("text", "No response")

            # Create new view to show result
            window = self.view.window()
            if window:
                output_view = window.create_output_panel(f"claude_{title.lower()}")
                output_view.run_command("append", {"characters": f"{title}:\n\n{text}\n"})
                output_view.set_read_only(True)
                window.run_command("show_panel", {"panel": f"output.claude_{title.lower()}"})

            sublime.status_message(f"Claude {title} complete")
        else:
            sublime.error_message("No response from Claude")

    def _show_error(self, error):
        """Show error message."""
        sublime.error_message(f"Claude API Error:\n\n{error}")
        sublime.status_message("Claude request failed")

    def is_enabled(self):
        """Enable only if there's text."""
        return self.view.size() > 0


class ClaudeRefactorCodeCommand(sublime_plugin.TextCommand):
    """Suggest refactoring for selected code."""

    def run(self, edit):
        selection = self.view.sel()[0]
        if selection.empty():
            sublime.status_message("Please select code to refactor")
            return

        code = self.view.substr(selection)
        sublime.status_message("Asking Claude for refactoring suggestions...")

        client = get_client()
        client.refactor_code(
            code,
            on_done=lambda result: self._show_result(result),
            on_error=lambda error: sublime.error_message(f"Error: {error}")
        )

    def _show_result(self, result):
        """Show refactoring suggestions."""
        content = result.get("content", [])
        if content and len(content) > 0:
            text = content[0].get("text", "No response")

            window = self.view.window()
            if window:
                output_view = window.create_output_panel("claude_refactor")
                output_view.run_command("append", {"characters": f"Refactoring Suggestions:\n\n{text}\n"})
                output_view.set_read_only(True)
                window.run_command("show_panel", {"panel": "output.claude_refactor"})

            sublime.status_message("Refactoring suggestions ready")

    def is_enabled(self):
        """Enable only if there's a selection."""
        return not self.view.sel()[0].empty()


class ClaudeReviewCodeCommand(sublime_plugin.TextCommand):
    """Review selected code."""

    def run(self, edit):
        selection = self.view.sel()[0]
        if selection.empty():
            region = sublime.Region(0, self.view.size())
            code = self.view.substr(region)
        else:
            code = self.view.substr(selection)

        sublime.status_message("Asking Claude to review code...")

        client = get_client()
        client.review_code(
            code,
            on_done=lambda result: self._show_result(result),
            on_error=lambda error: sublime.error_message(f"Error: {error}")
        )

    def _show_result(self, result):
        """Show code review."""
        content = result.get("content", [])
        if content and len(content) > 0:
            text = content[0].get("text", "No response")

            window = self.view.window()
            if window:
                output_view = window.create_output_panel("claude_review")
                output_view.run_command("append", {"characters": f"Code Review:\n\n{text}\n"})
                output_view.set_read_only(True)
                window.run_command("show_panel", {"panel": "output.claude_review"})

            sublime.status_message("Code review complete")


class ClaudeGenerateTestsCommand(sublime_plugin.TextCommand):
    """Generate tests for selected code."""

    def run(self, edit):
        selection = self.view.sel()[0]
        if selection.empty():
            sublime.status_message("Please select code to generate tests for")
            return

        code = self.view.substr(selection)
        sublime.status_message("Generating tests...")

        client = get_client()
        client.generate_tests(
            code,
            on_done=lambda result: self._show_result(result),
            on_error=lambda error: sublime.error_message(f"Error: {error}")
        )

    def _show_result(self, result):
        """Show generated tests."""
        content = result.get("content", [])
        if content and len(content) > 0:
            text = content[0].get("text", "No response")

            window = self.view.window()
            if window:
                output_view = window.create_output_panel("claude_tests")
                output_view.run_command("append", {"characters": f"Generated Tests:\n\n{text}\n"})
                output_view.set_read_only(True)
                window.run_command("show_panel", {"panel": "output.claude_tests"})

            sublime.status_message("Tests generated")

    def is_enabled(self):
        """Enable only if there's a selection."""
        return not self.view.sel()[0].empty()


class ClaudeGenerateDocstringCommand(sublime_plugin.TextCommand):
    """Generate docstring for selected code."""

    def run(self, edit):
        selection = self.view.sel()[0]
        if selection.empty():
            sublime.status_message("Please select a function or class")
            return

        code = self.view.substr(selection)
        sublime.status_message("Generating docstring...")

        client = get_client()
        client.generate_docstring(
            code,
            on_done=lambda result: self._insert_docstring(edit, result, selection),
            on_error=lambda error: sublime.error_message(f"Error: {error}")
        )

    def _insert_docstring(self, edit, result, selection):
        """Insert generated docstring."""
        content = result.get("content", [])
        if content and len(content) > 0:
            docstring = content[0].get("text", "").strip()

            # Show in panel for review
            window = self.view.window()
            if window:
                output_view = window.create_output_panel("claude_docstring")
                output_view.run_command("append", {"characters": f"Generated Docstring:\n\n{docstring}\n\nCopy this and paste it into your code."})
                output_view.set_read_only(True)
                window.run_command("show_panel", {"panel": "output.claude_docstring"})

            sublime.status_message("Docstring generated - see panel")

    def is_enabled(self):
        """Enable only if there's a selection."""
        return not self.view.sel()[0].empty()


class ClaudeAskCommand(sublime_plugin.WindowCommand):
    """Ask Claude a question about the current file or selection."""

    def run(self):
        self.window.show_input_panel(
            "Ask Claude:",
            "",
            self.on_done,
            None,
            None
        )

    def on_done(self, question):
        """Handle user's question."""
        if not question.strip():
            return

        # Get context from active view
        view = self.window.active_view()
        context = ""
        if view:
            selection = view.sel()[0]
            if not selection.empty():
                context = view.substr(selection)
            elif view.file_name():
                # Include file name as context
                context = f"File: {view.file_name()}"

        # Build message
        if context:
            message = f"Context:\n```\n{context}\n```\n\nQuestion: {question}"
        else:
            message = question

        sublime.status_message("Asking Claude...")

        client = get_client()
        client.send_message(
            messages=[{"role": "user", "content": message}],
            on_done=lambda result: self._show_answer(result, question),
            on_error=lambda error: sublime.error_message(f"Error: {error}")
        )

    def _show_answer(self, result, question):
        """Show Claude's answer."""
        content = result.get("content", [])
        if content and len(content) > 0:
            answer = content[0].get("text", "No response")

            output_view = self.window.create_output_panel("claude_ask")
            output_view.run_command("append", {
                "characters": f"Q: {question}\n\nA: {answer}\n\n{'='*80}\n\n"
            })
            output_view.set_read_only(True)
            self.window.run_command("show_panel", {"panel": "output.claude_ask"})

            sublime.status_message("Claude answered")


class ClaudeConfigureApiKeyCommand(sublime_plugin.ApplicationCommand):
    """Configure Anthropic API key."""

    def run(self):
        sublime.message_dialog(
            "Configure your Anthropic API key:\n\n"
            "Option 1 (Recommended): Set environment variable\n"
            "  export ANTHROPIC_API_KEY='sk-ant-...'\n\n"
            "Option 2: Add to settings\n"
            "  Preferences → Package Settings → Claude → Settings\n"
            '  {"api_key": "sk-ant-..."}\n\n'
            "Get your API key from:\n"
            "https://console.anthropic.com/"
        )
