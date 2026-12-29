.PHONY: help codex-commit claude-commit install-skills lego-set check-prints test-check-prints play-conveyor-3mf play-conveyor play-conveyor-credits play-conveyor-scan play-conveyor-import test-play-conveyor-import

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
	@echo "  play-conveyor-scan    List new Play Conveyor zips in ~/Downloads, without writing"
	@echo "  play-conveyor-import  Unpack the new Play Conveyor zips from ~/Downloads"
	@echo "  test-play-conveyor-import Test the Play Conveyor importer"
	@echo "  play-conveyor-credits Check remaining monthly Play Conveyor credits on Thangs"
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
	@python3 "Play Conveyor/merge-projects.py"
	@echo "Drafts created. Open every plate in Bambu Studio and complete the Auto Orient, layout, slicing and support checks in AGENTS.md before printing."

play-conveyor:
	@python3 "Play Conveyor/refresh-catalog.py"

play-conveyor-scan:
	@python3 "Play Conveyor/import-downloads.py"

play-conveyor-import:
	@python3 "Play Conveyor/import-downloads.py" --apply

test-play-conveyor-import:
	python3 "Play Conveyor/test_import_downloads.py"

play-conveyor-credits:
	@command -v codex >/dev/null || { echo "codex CLI is required" >&2; exit 127; }
	@printf '%s\n' 'Follow shared/skills/check-play-conveyor-credits/SKILL.md in this repository. Use Computer Use to read the current monthly credit balance for my Play Conveyor membership on Thangs. Do not spend credits or download models.' | codex exec -
