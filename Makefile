.PHONY: help test verify-docs verify-generated verify-evals verify-scripts regenerate

# Default target
.DEFAULT_GOAL := help

help:
	@echo "Usage: make [target]"
	@echo ""
	@echo "Targets:"
	@echo "  test              Run all checks and smoke tests"
	@echo "  verify-docs       Verify skill structure, references, and language"
	@echo "  verify-generated  Fail if marketplaces or host configs drifted"
	@echo "  verify-evals      Validate the eval cases"
	@echo "  verify-scripts    Run smoke tests for python and shell scripts"
	@echo "  regenerate        Rewrite generated marketplaces and host configs"

test: verify-docs verify-generated verify-evals verify-scripts

verify-docs:
	python3 scripts/verify-skills.py

verify-generated:
	python3 scripts/build-metadata.py --check

verify-evals:
	python3 scripts/check-evals.py

verify-scripts:
	python3 scripts/run-smoke-tests.py

regenerate:
	python3 scripts/build-metadata.py
