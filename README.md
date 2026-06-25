# LangGraph Streaming Agent

This repository demonstrates how to run a LangGraph agent with real‑time streaming output.  
The agent can answer user questions and invoke a simple calculator tool to evaluate arithmetic expressions.

## Features

- **Streaming**: Uses `agent.stream()` to receive tokens, messages, and updates in real time.
- **Real‑time text output**: Prints each token as it arrives, without buffering.
- **Step separators**: Inserts a clear separator when the agent moves to a new step.
- **Tool call display**: Shows tool calls and their arguments when they occur.
- **Simple calculator tool**: Evaluates basic arithmetic expressions.

## Prerequisites

- Python 3.10+
- An OpenAI API key (set as `OPENAI_API_KEY` environment variable)

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/langgraph-streaming-agent.git
cd langgraph-streaming-agent

# Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate   # On Windows use `.venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
# Ensure your OpenAI key is set
export OPENAI_API_KEY="sk-..."

# Run the agent
python main.py
```

You will be prompted for a question. The agent will stream its response token by token.  
If the agent decides to use the calculator tool, the tool call will be shown in the console.

Example:

```
User: What is 12 * 7?
assistant: 84
--- Step Completed ---

Done.
```

## Project Structure

```
├── main.py          # Entry point with streaming logic
├── README.md        # Documentation
├── requirements.txt # Python dependencies
└── .gitignore       # Ignore files
```

## Extending the Agent

To add more tools, simply create a new `ToolSpec` and add it to the `tools` list when constructing the `Agent`.  
The streaming logic will automatically handle the new tool calls.

## License

MIT License
