# Changelog

All notable changes to Claude AI for Sublime Text will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2025-12-31

### BREAKING CHANGES

#### Complete Architecture Rewrite
- **Migrated from LSP to direct Anthropic API integration**
- Previous versions used LSP server approach (which was based on a misunderstanding)
- Now directly calls Anthropic API without LSP dependencies
- This is a complete rewrite with no backwards compatibility

#### Why the Change?
- Research revealed that `claude-lsp` server does not exist
- Claude Code is an LSP *client* (uses LSP servers), not an LSP server provider
- Direct API approach is simpler, more reliable, and doesn't require external server installation

### Added

#### Core Features
- **Direct Anthropic API Integration** - No LSP server required
- **7 AI-Powered Commands:**
  - `Claude: Explain Code` - Get detailed code explanations
  - `Claude: Refactor Code` - Receive refactoring suggestions
  - `Claude: Review Code` - Professional code review
  - `Claude: Generate Tests` - Auto-generate unit tests
  - `Claude: Generate Docstring` - Generate documentation
  - `Claude: Ask Question` - Interactive Q&A with context
  - `Claude: Configure API Key` - Setup instructions

#### Architecture
- Built-in HTTP client using `urllib.request` (no external dependencies)
- Threading for non-blocking API calls
- Clean separation: `api_client.py` and `commands.py`
- Simple plugin structure (no boot.py, no LSP complexity)

#### Menu Integration
- **Edit → Claude AI** submenu with all commands
- **Preferences → Package Settings → Claude** for configuration
- Removed LSP-specific menus

#### Output Display
- Results displayed in dedicated "Claude Response" output panel
- Read-only view for better readability
- Auto-scrolls to top for each response

#### Configuration
- `Claude.sublime-settings` for model and parameter configuration
- Environment variable support for API key (`ANTHROPIC_API_KEY`)
- Fallback to settings file for API key (with security warning)
- Configurable model, max_tokens, and temperature

#### Supported Models
- `claude-opus-4-5-20251101` - Most powerful
- `claude-sonnet-4-5-20250929` - Balanced (recommended)
- `claude-haiku-4-5-20250929` - Fast and economical

#### Documentation
- Complete rewrite of README.md for API approach
- Updated INSTALLATION.md with API-specific setup
- New QUICK_START.md focused on API usage
- Updated CHANGELOG.md to document the transition

### Removed

#### LSP-Related Files
- `boot.py` - No longer needed
- `LSP-claude.sublime-settings` - Replaced by `Claude.sublime-settings`
- `LSP-claude.sublime-commands` - Replaced by `Claude.sublime-commands`
- `dependencies.json` - No LSP dependency required
- `Default.sublime-keymap` - Removed keyboard shortcuts
- `example.sublime-project` - LSP-specific example

#### Documentation
- `MIGRATION.md` - No longer applicable
- `VERIFICATION.md` - LSP-specific verification
- `EXTENDING.md` - LSP-specific extension guide
- `CLARIFICATION.md` - Explained the misunderstanding
- `messages.json` and `messages/install.txt` - Package Control messages

#### Commands
- All LSP switching commands (Switch to Claude/Copilot, etc.)
- LSP status check commands
- LSP sign in/out commands

### Changed

- **Package name remains:** `LSP-claude` (for consistency, though no longer LSP-based)
- **Repository name remains:** `sublime-lsp-claude`
- **Installation location remains:** Same Packages folder

### Technical Details

#### Requirements
- Sublime Text 4 (Build 4107 or newer)
- Anthropic API Key
- Internet connection
- **No LSP package required**
- **No claude-lsp server required**

#### API Integration
- Uses Anthropic Messages API v1
- Default model: `claude-sonnet-4-5-20250929`
- Default max_tokens: 4096
- Default temperature: 0.7
- HTTPS communication with api.anthropic.com

### Migration Guide

#### From 1.x (LSP version)

If you were using the previous LSP-based version:

1. **Backup your settings** (if any custom configuration)
2. **Remove environment:** No need for claude-lsp server anymore
3. **Set up API key:**
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```
4. **Update the plugin:**
   ```bash
   cd ~/Library/Application\ Support/Sublime\ Text/Packages/LSP-claude
   git pull
   ```
5. **Restart Sublime Text**
6. **Test:** Select code → `Claude: Explain Code`

#### From LSP-Copilot

This plugin no longer provides LSP server switching functionality. It's a standalone AI assistant:

- Use `LSP-claude` for AI code assistance (explanations, reviews, etc.)
- Use `LSP-copilot` or other LSP plugins for code completion
- They can coexist without conflict

---

## [1.0.0] - 2025-12-31 (Deprecated)

### Note
This version was based on the incorrect assumption that a `claude-lsp` server exists. It has been completely replaced by version 2.0.0 with direct API integration.

### Added (Original LSP Version)
- LSP server integration attempt
- Server switching commands
- LSP-based menu structure
- Comprehensive documentation for LSP approach

### Issues
- `claude-lsp` server does not exist
- Complex setup requirements
- Dependency on non-existent external server

---

## Version History

- **2.0.0** (2025-12-31) - Complete rewrite with direct API integration
- **1.0.0** (2025-12-31) - Initial LSP version (deprecated)

---

## Upgrade Guide

### Upgrading to 2.0.0

1. Pull latest changes:
   ```bash
   cd ~/Library/Application\ Support/Sublime\ Text/Packages/LSP-claude
   git pull
   ```

2. Set API key (if not already set):
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```

3. Restart Sublime Text

4. Verify installation:
   - Select code → `Claude: Explain Code`
   - Check for response in bottom panel

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to contribute to this project.

## Support

- [GitHub Issues](https://github.com/piece601/sublime-lsp-claude/issues)
- [Documentation](README.md)
- [Anthropic API Documentation](https://docs.anthropic.com/)
