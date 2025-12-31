# Contributing to Claude AI for Sublime Text

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing.

## Getting Started

### Prerequisites

1. Sublime Text 4 (Build 4107+)
2. Python 3.8+ (comes with Sublime Text)
3. Git
4. Anthropic API Key (for testing)

### Setting Up Development Environment

1. Fork the repository on GitHub

2. Clone your fork:
```bash
cd ~/Library/Application\ Support/Sublime\ Text/Packages/
git clone https://github.com/yourusername/sublime-lsp-claude.git LSP-claude
cd LSP-claude
```

3. Add upstream remote:
```bash
git remote add upstream https://github.com/piece601/sublime-lsp-claude.git
```

4. Set up API key for testing:
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

5. Create a development branch:
```bash
git checkout -b feature/your-feature-name
```

## Development Guidelines

### Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and single-purpose
- Use type hints where appropriate

### Python Code Example

```python
def send_api_request(self, prompt: str, code: str = "") -> dict:
    """
    Send a request to the Anthropic API.

    Args:
        prompt: The system prompt or instruction
        code: Optional code context

    Returns:
        dict: API response containing the message
    """
    # Implementation
    pass
```

### JSON Configuration

- Use 2 spaces for indentation (Sublime Text standard)
- No trailing commas (strict JSON)
- Include clear key names

## Project Structure

```
LSP-claude/
├── plugin/
│   ├── __init__.py       # Plugin exports
│   ├── api_client.py     # Anthropic API client
│   └── commands.py       # Sublime Text commands
├── Claude.sublime-settings     # Default settings
├── Claude.sublime-commands     # Command palette entries
├── Main.sublime-menu          # Menu integration
└── [Documentation files]
```

### Key Files

- **plugin/api_client.py**: Core API integration
  - `ClaudeAPIClient` class handles all API communication
  - Methods for different AI tasks (explain, refactor, review, etc.)
  - Threading for non-blocking requests

- **plugin/commands.py**: Sublime Text command implementations
  - 7 command classes (TextCommand, WindowCommand, ApplicationCommand)
  - Each command extracts context and calls API client
  - Results displayed in output panel

- **Claude.sublime-settings**: Configuration
  - Model selection
  - max_tokens and temperature parameters
  - Optional API key storage (not recommended)

## Making Changes

### 1. Create a Branch

Always create a new branch for your changes:

```bash
git checkout -b feature/add-new-command
git checkout -b fix/api-error-handling
git checkout -b docs/update-readme
```

### 2. Make Your Changes

#### Adding a New Command

1. Add method to `ClaudeAPIClient` in `api_client.py`:
```python
def your_new_feature(self, code, on_done, on_error=None):
    """Your feature description."""
    prompt = "Your system prompt here"
    user_message = f"Code:\n\n{code}"

    messages = [{"role": "user", "content": user_message}]
    self.send_message(messages, prompt, on_done, on_error)
```

2. Add command class in `commands.py`:
```python
class ClaudeYourFeatureCommand(sublime_plugin.TextCommand):
    def run(self, edit):
        # Get selected code or entire file
        code = self._get_code()
        if not code:
            sublime.status_message("No code to process")
            return

        # Call API
        client = ClaudeAPIClient()
        client.your_new_feature(code, self._on_done, self._on_error)

    def _get_code(self):
        # Implementation
        pass

    def _on_done(self, response):
        # Display result
        pass

    def _on_error(self, error):
        # Handle error
        pass
```

3. Export in `plugin/__init__.py`:
```python
from .commands import (
    # ... existing imports
    ClaudeYourFeatureCommand,
)
```

4. Add to `Claude.sublime-commands`:
```json
{
  "caption": "Claude: Your Feature",
  "command": "claude_your_feature"
}
```

5. Add to menu in `Main.sublime-menu` if appropriate

#### Modifying API Client

- Keep error handling robust
- Use threading for all API calls
- Provide clear error messages
- Test with different response types

#### Updating Documentation

- Update README.md with new features
- Add examples to QUICK_START.md
- Document changes in CHANGELOG.md
- Update INSTALLATION.md if setup changes

### 3. Test Your Changes

1. Restart Sublime Text (or use `Ctrl+` ` → `window.run_command("reload_plugin")`)
2. Test the new/modified functionality:
   - Try with selected code
   - Try with entire file
   - Try with no selection
   - Test error cases (no API key, invalid code, etc.)
3. Check the Console for errors (`Ctrl+` `)
4. Test with different file types if applicable

### 4. Write Tests (Future)

Currently, we don't have automated tests, but contributions adding test infrastructure are welcome!

### 5. Commit Your Changes

Write clear, descriptive commit messages:

```bash
git commit -m "Add code optimization command

- Add optimize_code method to API client
- Create ClaudeOptimizeCodeCommand
- Add command to palette and menu
- Update documentation with examples"
```

### 6. Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### 7. Create a Pull Request

1. Go to your fork on GitHub
2. Click "New Pull Request"
3. Select your branch
4. Fill in the PR template (see below)

## Pull Request Guidelines

### PR Checklist

- [ ] Code follows PEP 8 style guidelines
- [ ] Changes have been tested in Sublime Text
- [ ] Documentation has been updated
- [ ] Commit messages are clear and descriptive
- [ ] No sensitive information (API keys) in code
- [ ] Changes are focused on a single issue/feature

### PR Description Template

```markdown
## Description
Brief description of what this PR does

## Motivation
Why is this change needed? What problem does it solve?

## Changes Made
- Add new "Optimize Code" command
- Improve error handling in API client
- Update documentation

## Testing
How to test these changes:
1. Select some Python code
2. Run "Claude: Optimize Code"
3. Verify optimization suggestions appear in output panel

## Screenshots (if applicable)
Add screenshots for UI changes

## Related Issues
Fixes #123
Related to #456
```

## Reporting Bugs

### Before Reporting

1. Check existing issues
2. Try to reproduce the bug
3. Collect relevant information:
   - Sublime Text version and build
   - Operating system
   - Console output (with API key removed!)
   - Steps to reproduce

### Bug Report Template

```markdown
## Description
Clear description of the bug

## Steps to Reproduce
1. Open a Python file
2. Select code
3. Run "Claude: Explain Code"
4. Observe error in console

## Expected Behavior
Should display explanation in output panel

## Actual Behavior
Console shows: "AttributeError: ..."

## Environment
- Sublime Text version: Build 4169
- OS: macOS 14.2
- Claude plugin version: 2.0.0

## Console Output
```
[Paste relevant console output here - REMOVE API KEY!]
```

## Additional Context
This only happens with JavaScript files, Python works fine.
```

## Feature Requests

We welcome feature requests! Please:

1. Check if the feature already exists
2. Search existing issues for similar requests
3. Describe the feature clearly
4. Explain the use case

### Feature Request Template

```markdown
## Feature Description
Add ability to compare two code snippets

## Use Case
When refactoring, I want to compare the original and refactored versions to understand the changes better.

## Proposed Implementation
1. Command: "Claude: Compare Code Versions"
2. User selects two regions or provides two code blocks
3. Claude explains the differences

## Alternatives Considered
- Manual side-by-side comparison
- External diff tools (but those don't explain *why* things changed)
```

## Documentation Contributions

Documentation improvements are always welcome:

- Fix typos and grammar
- Add examples
- Clarify instructions
- Add missing information
- Translate to other languages
- Update outdated content

## Code Review Process

1. Maintainers will review your PR
2. Address any requested changes
3. Participate in discussion
4. Once approved, your PR will be merged
5. Your contribution will be included in the next release

## Development Tips

### Hot Reloading

After making changes, you can reload the plugin without restarting:

```python
# In Sublime Console (Ctrl+`)
window.run_command("reload_plugin")
```

### Debugging

1. Use `print()` statements (output goes to Console)
2. Check Console for errors: `Ctrl+` `
3. Use `sublime.status_message()` for user-facing messages
4. Use `sublime.error_message()` for critical errors

### API Testing

Test API calls manually in Console:

```python
from LSP-claude.plugin.api_client import ClaudeAPIClient
client = ClaudeAPIClient()
client.explain_code("def hello(): print('hi')", lambda r: print(r), lambda e: print(e))
```

## Security Guidelines

- **Never commit API keys** to the repository
- Use environment variables for sensitive data
- Review code for potential security issues
- Don't log sensitive information

## Questions?

If you have questions:

- Open a GitHub issue with the "question" label
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Thank You!

Your contributions make this project better for everyone. We appreciate your time and effort!
