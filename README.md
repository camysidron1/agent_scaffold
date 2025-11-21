# Agent Scaffold

A scaffold repository for building Python applications with Anthropic API integration.

## Setup

1. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -e .
   ```

3. **Configure your API key:**
   ```bash
   cp .env.example .env
   ```

   Edit `.env` and add your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your_actual_api_key_here
   ```

## Usage

Run the example application:
```bash
python main.py
```

This will make a simple API call to Claude and display the response.

## Project Structure

```
agent_scaffold/
├── main.py              # Main application entry point
├── pyproject.toml       # Project dependencies and configuration
├── .env.example         # Example environment variables
├── .env                 # Your actual environment variables (not in git)
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## Development

Install development dependencies:
```bash
pip install -e ".[dev]"
```

This includes:
- `pytest` for testing
- `black` for code formatting
- `ruff` for linting

## Next Steps

- Add your application logic to `main.py`
- Create additional modules as needed
- Write tests in a `tests/` directory
- Configure additional tools in `pyproject.toml`
