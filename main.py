import os
from langgraph import Agent, ToolSpec
from langchain.chat_models import ChatOpenAI
from langgraph.schema import TokenChunk, MessageChunk, UpdateChunk

# Simple calculator tool
def calculator_tool(input: str) -> str:
    """Evaluates a basic arithmetic expression."""
    try:
        # Allow only numbers and basic operators
        allowed_chars = "0123456789+-*/(). "
        if any(c not in allowed_chars for c in input):
            return "Error: Invalid characters in expression."
        # Evaluate safely
        return str(eval(input, {"__builtins__": None}, {}))
    except Exception as e:
        return f"Error: {e}"

calculator_spec = ToolSpec(
    name="calculator",
    description="Evaluates simple arithmetic expressions.",
    func=calculator_tool,
)

# Create the agent
agent = Agent(
    llm=ChatOpenAI(temperature=0),
    tools=[calculator_spec],
)

def format_message(message: dict) -> str:
    """Format a message dict for console output."""
    role = message.get("role", "assistant")
    content = message.get("content", "")
    out = f"{role}: {content}"
    tool_calls = message.get("tool_calls", [])
    for call in tool_calls:
        name = call.get("name", "")
        args = call.get("arguments", {})
        out += f"\n  Tool: {name} Args: {args}"
    return out

def main():
    # Prompt user for input
    user_input = input("User: ")
    init_state = {"messages": [{"role": "user", "content": user_input}]}

    # Start streaming
    stream = agent.stream(
        init_state,
        stream_mode=["messages", "updates"],
    )

    last_message = None
    prev_step = None

    for chunk in stream:
        if isinstance(chunk, TokenChunk):
            # Real‑time token output
            print(chunk.token, end="", flush=True)
        elif isinstance(chunk, MessageChunk):
            # Full message received
            last_message = chunk.message
            print(last_message.get("content", ""), end="", flush=True)
            if chunk.langgraph_step != prev_step:
                print("\n--- Step Completed ---\n")
                prev_step = chunk.langgraph_step
        elif isinstance(chunk, UpdateChunk):
            # Tool call or other update
            data = chunk.data
            if "model" in data and last_message:
                print("\n" + format_message(last_message) + "\n")
        else:
            # Unknown chunk type; ignore
            pass

    print("\nDone.")

if __name__ == "__main__":
    main()
