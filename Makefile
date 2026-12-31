.PHONY: help install man dev test lint format type-check security complexity fuzz pip-compile clean examples demo check

PYTHON ?= python3
POETRY ?= poetry
MAN_PYTHON ?= $(POETRY) run python

help: ## Show this help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | \
		awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# GNUmakefile, which GNU make reads first, has the Unix install contract.
ifndef GNUMAKEFILE_LOADED
install: ## Install production dependencies
	$(POETRY) install --only main
endif

dev: ## Install all dependencies (including dev)
	$(POETRY) install

test: ## Run tests
	$(POETRY) run pytest tests/ -v

lint: ## Run linters (ruff + black check)
	$(POETRY) run ruff check camt053_mcp/ tests/
	$(POETRY) run black --check camt053_mcp/ tests/

format: ## Auto-format code (ruff fix + black)
	$(POETRY) run ruff check --fix camt053_mcp/ tests/
	$(POETRY) run black camt053_mcp/ tests/

type-check: ## Run mypy type checking
	$(POETRY) run mypy camt053_mcp/

security: ## Run security scan (bandit)
	$(POETRY) run bandit -r camt053_mcp/ -c pyproject.toml 2>/dev/null || \
		$(POETRY) run bandit -r camt053_mcp/ -ll

complexity: ## Check complexity vs complexity-baseline.json (needs requirements/complexity.txt)
	$(PYTHON) scripts/check_complexity.py

fuzz: ## Run the Atheris fuzz harness locally (set RUNS to override)
	$(PYTHON) -m pip install atheris
	$(PYTHON) fuzz/fuzz_parser.py -atheris_runs=$(or $(RUNS),100000)

pip-compile: ## Regenerate hash-pinned requirements/*.txt from requirements/*.in
	@command -v uv >/dev/null || { echo "uv is required: https://docs.astral.sh/uv/"; exit 1; }
	@for f in requirements/*.in; do \
		[ "$$f" = requirements/build.in ] && continue; \
		echo "compiling $$f"; \
		uv pip compile --quiet --generate-hashes --universal \
			--python-version 3.11 "$$f" -o "$${f%.in}.txt"; \
	done
	@echo "compiling requirements/build.in (3.12, the toolchain's Python: filelock 4.2.1 needs 3.11)"
	@uv pip compile --quiet --generate-hashes --universal \
		--python-version 3.12 requirements/build.in -o requirements/build.txt

man: ## Generate the manual pages in build/man from the CLI definition
	$(MAN_PYTHON) scripts/gen_cli_docs.py --out-dir $(or $(BUILD),build)

clean: ## Remove build artifacts and caches
	rm -rf build/ dist/ *.egg-info .eggs/
	rm -rf .pytest_cache/ .mypy_cache/ .ruff_cache/ htmlcov/
	rm -rf coverage.xml .coverage
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name '*.pyc' -delete 2>/dev/null || true

examples: ## Verify example scripts run
	$(POETRY) run python examples/mcp_tools.py

demo: ## Generate terminal demo GIF using VHS
	vhs .github/demo.tape

check: lint type-check test examples ## Run all checks
