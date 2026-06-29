# AI Agent Practice

This project is a small experiment with a Gemini-powered coding assistant. It accepts a natural-language prompt, sends it to the model with tool access, and can inspect files, run Python scripts, and write files in the sample project folder.

## What’s included
- main.py: the CLI entry point for running the assistant
- prompts.py: the system prompt that guides the agent
- call_function.py: routes tool calls to the available handlers
- functions/: helpers for listing files, reading files, running Python files, and writing files
- calculator/: a simple example project used for exercising the agent

## Setup
1. Create a .env file containing your Gemini API key:
   GEMINI_API_KEY=your_api_key_here
2. Install dependencies with:
   uv sync
3. Run the assistant with a prompt such as:
   uv run python main.py "List the files in the calculator folder"

This repository is intended as a hands-on practice project for working with tool-using AI agents.
