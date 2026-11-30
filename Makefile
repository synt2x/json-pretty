.PHONY: help test run install clean

help:
	@echo "Usage: make <target>"
	@echo ""
	@echo "  test     Run the test suite"
	@echo "  run      Show a demo formatting"
	@echo "  install  Install locally with pipx"
	@echo "  clean    Remove caches and build artifacts"

test:
	python -m pytest -q

run:
	echo '{"b":2,"a":{"d":4,"c":3}}' | python json_pretty.py --sort

install:
	pipx install .

clean:
	rm -rf __pycache__ tests/__pycache__ .pytest_cache build dist *.egg-info
