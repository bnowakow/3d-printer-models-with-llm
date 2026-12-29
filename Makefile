# Codex never runs with the default xhigh effort from ~/.codex/config.toml.
CODEX_EFFORT ?= low
export CODEX_EFFORT

.PHONY: help codex-commit claude-commit install-skills lego-set check-prints test-check-prints play-conveyor-3mf play-conveyor play-conveyor-credits play-conveyor-scan play-conveyor-import test-play-conveyor-import

.DEFAULT_GOAL := help

CODEX_SKILLS_DIR ?= $(if $(CODEX_HOME),$(CODEX_HOME),$(HOME)/.codex)/skills
CLAUDE_SKILLS_DIR ?= $(if $(CLAUDE_CONFIG_DIR),$(CLAUDE_CONFIG_DIR),$(HOME)/.claude)/skills

# COLOR=auto colors help only on a terminal; COLOR=always|never overrides it.
# NO_COLOR, when present, always disables color.
COLOR ?= auto
export COLOR

help:
	@bold=; blue=; cyan=; reset=; \
	if [ -z "$${NO_COLOR+x}" ]; then \
		use=; \
		case "$$COLOR" in \
			always) use=1 ;; \
			auto) if [ -t 1 ] && [ "$$TERM" != dumb ]; then use=1; fi ;; \
		esac; \
		if [ -n "$$use" ]; then \
			bold=$$(printf '\033[1;32m'); blue=$$(printf '\033[1;94m'); \
			cyan=$$(printf '\033[36m'); reset=$$(printf '\033[0m'); \
		fi; \
	fi; \
	title() { printf '%s%s%s\n' "$$bold" "$$1" "$$reset"; }; \
	section() { printf '\n  %s%s%s\n' "$$blue" "$$1" "$$reset"; }; \
	row() { name=$$(printf '%-26s' "$$1"); printf '    %s%s%s %s\n' "$$cyan" "$$name" "$$reset" "$$2"; }; \
	title '3D printer models: Makefile targets'; \
	section 'Print files'; \
	row check-prints 'Check STL meshes, and 3MF projects against their guides'; \
	row test-check-prints 'Test the print file checker'; \
	row 'lego-set SET_ID=11206' 'Create or locate a set directory under lego/'; \
	section 'Play Conveyor'; \
	row play-conveyor 'Refresh the local download checklist'; \
	row play-conveyor-scan 'List new zips in ~/Downloads, without writing'; \
	row play-conveyor-import 'Unpack the new zips from ~/Downloads'; \
	row test-play-conveyor-import 'Test the importer'; \
	row play-conveyor-3mf 'Build private, source-labelled Bambu Studio 3MF drafts'; \
	row play-conveyor-credits 'Check monthly credits on Thangs (CODEX_EFFORT=low|medium|high)'; \
	section 'Repository'; \
	row codex-commit 'Commit staged changes with Codex (CODEX_EFFORT=low|medium|high)'; \
	row claude-commit 'Commit staged changes with Claude, and optionally push'; \
	row install-skills 'Link repository skills (CODEX_SKILLS_DIR=, CLAUDE_SKILLS_DIR=)'; \
	printf '\nHelp colors: COLOR=auto|always|never; NO_COLOR disables them.\n'

export SET_ID

lego-set:
	@case "$$SET_ID" in \
		''|*[!0-9]*) echo "Usage: make lego-set SET_ID=11206" >&2; exit 2 ;; \
	esac
	@mkdir -p "lego/$$SET_ID"
	@printf '%s\n' "lego/$$SET_ID"

install-skills:
	@bash "shared/utilities/install-skills.sh" "$(CODEX_SKILLS_DIR)" "$(CLAUDE_SKILLS_DIR)"

codex-commit:
	"shared/utilities/codex-commit.sh"

# Same flow as codex-commit, with Claude Code writing the message and resolving pull conflicts.
claude-commit:
	"shared/utilities/claude-commit.sh"

check-prints:
	@python3 "shared/utilities/check-print-files.py"

test-check-prints:
	python3 "shared/utilities/test_check_print_files.py"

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
	@case "$$CODEX_EFFORT" in \
		low|medium|high) ;; \
		*) echo "Unsupported CODEX_EFFORT '$$CODEX_EFFORT'; use low, medium or high." >&2; exit 2 ;; \
	esac
	@command -v codex >/dev/null || { echo "codex CLI is required" >&2; exit 127; }
	@printf '%s\n' 'Follow shared/skills/check-play-conveyor-credits/SKILL.md in this repository. Use Computer Use to read the current monthly credit balance for my Play Conveyor membership on Thangs. Do not spend credits or download models.' | codex exec -c "model_reasoning_effort=$$CODEX_EFFORT" -
