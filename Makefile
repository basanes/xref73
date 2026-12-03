# xref73 pipeline. Targets stay thin and delegate to the CLI.
# NOTE: recipe lines must start with a TAB, not spaces.

UV  ?= uv
RUN := $(UV) run
CLI := $(RUN) python -m xref73.cli

.DEFAULT_GOAL := help
.NOTPARALLEL:
.PHONY: help all data build evaluate figures test lint typecheck

help: ## List available targets
	@grep -E '^[a-z]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  %-10s %s\n", $$1, $$2}'

all: data build evaluate figures ## Run the full pipeline in order

data: ## Acquire and validate input data
	$(CLI) data

build: ## Build typed, scored and explained links
	$(CLI) build

evaluate: ## Evaluate links and write metrics
	$(CLI) evaluate

figures: ## Render the arc diagram and figures
	$(CLI) figures

test: ## Run pytest with coverage (network disabled)
	$(RUN) pytest

lint: ## Ruff lint and format check
	$(RUN) ruff check .
	$(RUN) ruff format --check .

typecheck: ## mypy (strict) on src/
	$(RUN) mypy
