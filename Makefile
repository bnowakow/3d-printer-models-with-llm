.PHONY: help codex-commit claude-commit install-skills

.DEFAULT_GOAL := help

CODEX_SKILLS_DIR ?= $(if $(CODEX_HOME),$(CODEX_HOME),$(HOME)/.codex)/skills
CLAUDE_SKILLS_DIR ?= $(if $(CLAUDE_CONFIG_DIR),$(CLAUDE_CONFIG_DIR),$(HOME)/.claude)/skills

help:
	@echo "Available targets"
	@echo ""
	@echo "  codex-commit          Commit staged changes with Codex, and optionally push"
	@echo "  claude-commit         Commit staged changes with Claude, and optionally push"
	@echo "  install-skills        Link repository skills for Codex and Claude Code"

install-skills:
	@bash shared/utilities/install-skills.sh "$(CODEX_SKILLS_DIR)" "$(CLAUDE_SKILLS_DIR)"

codex-commit:
	shared/utilities/codex-commit.sh

# Same flow as codex-commit, with Claude Code writing the message and resolving pull conflicts.
claude-commit:
	shared/utilities/claude-commit.sh
