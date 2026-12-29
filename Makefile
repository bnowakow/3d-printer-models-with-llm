.PHONY: help codex-commit claude-commit install-skills lego-set check-prints test-check-prints play-conveyor-3mf play-conveyor

.DEFAULT_GOAL := help

CODEX_SKILLS_DIR ?= $(if $(CODEX_HOME),$(CODEX_HOME),$(HOME)/.codex)/skills
CLAUDE_SKILLS_DIR ?= $(if $(CLAUDE_CONFIG_DIR),$(CLAUDE_CONFIG_DIR),$(HOME)/.claude)/skills

help:
	@echo "Available targets"
	@echo ""
	@echo "  codex-commit          Commit staged changes with Codex, and optionally push"
	@echo "  claude-commit         Commit staged changes with Claude, and optionally push"
	@echo "  install-skills        Link repository skills for Codex and Claude Code"
	@echo "  lego-set SET_ID=11206 Create or locate a set directory under lego/"
	@echo "  play-conveyor        Refresh Play Conveyor local download checklist"
	@echo "  check-prints          Check STL meshes, and 3MF projects against their guides"
	@echo "  test-check-prints     Test the print file checker"
	@echo "  play-conveyor-3mf     Build a private, source-labelled Bambu Studio 3MF"

export SET_ID

lego-set:
	@case "$$SET_ID" in \
		''|*[!0-9]*) echo "Usage: make lego-set SET_ID=11206" >&2; exit 2 ;; \
	esac
	@mkdir -p "lego/$$SET_ID"
	@printf '%s\n' "lego/$$SET_ID"

install-skills:
	@bash shared/utilities/install-skills.sh "$(CODEX_SKILLS_DIR)" "$(CLAUDE_SKILLS_DIR)"

codex-commit:
	shared/utilities/codex-commit.sh

# Same flow as codex-commit, with Claude Code writing the message and resolving pull conflicts.
claude-commit:
	shared/utilities/claude-commit.sh

check-prints:
	@python3 shared/utilities/check-print-files.py

test-check-prints:
	python3 shared/utilities/test_check_print_files.py

play-conveyor-3mf:
	@command -v codex >/dev/null || { echo "codex CLI is required" >&2; exit 127; }
	@printf '%s\n' 'Follow shared/skills/create-play-conveyor-3mf/SKILL.md in this repository. Create and verify the private Play Conveyor 3MF from Play Conveyor/models. Perform every Bambu Studio Auto Orient, plate layout, slice, support, and save check required by AGENTS.md. Do not commit or publish copyrighted source files or the resulting project.' | codex exec -

play-conveyor:
	@python3 "Play Conveyor/refresh-catalog.py"
