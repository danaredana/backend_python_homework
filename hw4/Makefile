ifeq ($(OS),Windows_NT)
PYTHON ?= python
VENV := ../.venv
PYTHON3 := $(VENV)/Scripts/python.exe
else
PYTHON ?= python3
VENV := .venv
PYTHON3 := $(VENV)/bin/python3
endif

PIP := $(PYTHON3) -m pip
TESTS := $(PYTHON3) -m pytest -v ./test_controllers.py

.PHONY: venv install_requirements run test

venv: $(PYTHON3)

$(PYTHON3):
	$(PYTHON) -m venv $(VENV)

install_requirements: venv
	$(PIP) install -r requirements.txt

run:
	cd .. && "$(abspath $(PYTHON3))" -m hw4.server

test:
	$(TESTS)
