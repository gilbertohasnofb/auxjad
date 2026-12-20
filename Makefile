PYTHON := .venv/bin/python

.PHONY: black-check \
		black-reformat \
		build \
		build-check \
		check \
		clean \
		docs-clean \
		docs-html \
		docs-release \
		isort-check \
		isort-reformat \
		pytest \
		reformat \
		release \
		release-website \
		ruff-check \
		ruff-fix \
		setup

# Setup
.venv/.installed: requirements.txt requirements-dev.txt requirements-test.txt
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -r requirements.txt
	.venv/bin/pip install -r requirements-dev.txt
	.venv/bin/pip install -r requirements-test.txt
	touch .venv/.installed
setup: .venv/.installed

# Formatting and linting
black-check:
	@$(PYTHON) -m black --check --diff .
black-reformat:
	@$(PYTHON) -m black .
isort-check:
	@$(PYTHON) -m isort --check-only --diff .
isort-reformat:
	@$(PYTHON) -m isort .
ruff-check:
	@$(PYTHON) -m ruff check .
ruff-fix:
	@$(PYTHON) -m ruff check --fix .
check: black-check isort-check ruff-check
reformat: black-reformat isort-reformat ruff-fix

# Unit testing
pytest:
	@$(PYTHON) -m pytest

# Building documentation
docs-clean:
	$(MAKE) -C docs/ docs-clean
docs-html:
	$(MAKE) -C docs/ docs-html
docs-release:
	$(MAKE) -C docs/ docs-release
release-website: docs-release
	rm -Rf auxjad-docs/
	git clone https://github.com/gilbertohasnofb/auxjad-docs auxjad-docs
	rsync -rtv --delete --exclude=.git --exclude=README.rst docs/_build/html/ auxjad-docs/ && \
	cd auxjad-docs && \
	touch .nojekyll && \
	git add -A && \
	(git diff --cached --quiet || git commit -m "Update docs") && \
	git push -u origin main
	rm -Rf auxjad-docs/

# Building library
clean:
	find . -type f -name "*.pyc" -not -path "./.venv/*" -delete
	find . -type d -name "__pycache__" -not -path "./.venv/*" -exec rm -rf {} +
	rm -rf *.egg-info .cache build dist
build: clean setup
	@$(PYTHON) -m build
build-check: build
	@$(PYTHON) -m twine check --strict dist/*

# Releasing
release: setup check pytest build
	@$(PYTHON) -m twine upload dist/*.tar.gz
	$(MAKE) release-website
