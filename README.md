# AI Code Reviewer

CLI tool that sends a code snippet to a Groq-hosted LLM and prints a structured review report.

## Features
- Accepts a code snippet from stdin
- Uses a system prompt to enforce JSON output
- Validates the response with Pydantic
- Formats results for the terminal

## Requirements
- Python 3.10+ recommended
- A Groq API key

## Setup
1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set environment variables (PowerShell example):

```powershell
$env:GROQ_API_KEY="your_key_here"
```

## Run
```bash
python app.py
```

## Usage
- Paste a single code snippet when prompted.
- Type `clear` to reset the conversation history.
- Type `exit` to quit.

## Project Structure
- app.py: CLI entrypoint and response validation
- reviewer.py: Groq API client and chat orchestration
- config.py: Model name and system prompt
- utils/formatter.py: CLI output formatting

## Internal Flow
1. app.py initializes a system-only chat history via `new_history()`.
2. User input is wrapped in a fenced code block and sent to `review_code()`.
3. The Groq response is parsed as JSON.
4. Pydantic validates the response schema with `ReviewedCode`.
5. formatter prints a human-readable report.

## Configuration
- `MODEL` and `SYSTEM_PROMPT` live in config.py.
- `GROQ_API_KEY` is read from the environment via python-dotenv.

## Notes
- The reviewer must respond with valid JSON only; otherwise the CLI shows an error.
- This tool is designed for code-only input. Non-code input triggers an error response.
