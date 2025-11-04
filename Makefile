 .PHONY: install lint test run build

install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

lint:
	flake8 .

test:
	pytest -q

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

build:
	docker build -t compliant-chat-framework:latest .
