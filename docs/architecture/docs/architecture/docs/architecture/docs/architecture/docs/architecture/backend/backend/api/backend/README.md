# U-TRUST AI Backend

## Purpose
The central backend for the U-TRUST AI Smartphone Trust Intelligence Ecosystem.

## Technology
- Python
- FastAPI
- Uvicorn
- Pydantic

## Application Structure

- api/main.py: Main application entry point.
- requirements.txt: Backend dependencies.

## Running Locally

Install dependencies:

pip install -r backend/requirements.txt

Start the application:

uvicorn backend.api.main:app --reload

## API Documentation

Once running, visit:

/docs

## Development Principles

- U-TRUST owns its source code.
- Security and privacy by design.
- Evidence-based device verification.
- Modular architecture.
- Replaceable AI providers.
