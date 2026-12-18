# AutoGen HR Assistant Agent

An AutoGen `AssistantAgent` whose system message is "You are an HR assistant." The script asks it to write a 5-line job description for a Junior Python Developer and prints the reply. AutoGen runs on asyncio, so the script is built around an `async def main()` started with `asyncio.run(main())` rather than plain top-level code.

The agent uses OpenAI (`gpt-4o-mini` by default) through AutoGen's OpenAI model client.

## Setup

1. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and put your OpenAI API key in it. `OPENAI_MODEL` is optional and defaults to `gpt-4o-mini`:

   ```
   OPENAI_API_KEY=your-openai-api-key-here
   OPENAI_MODEL=gpt-4o-mini
   ```

   `.env` is listed in `.gitignore`, so your key won't be committed.

## Run

```
python hr_assistant.py
```

The script prints the agent's job description.

## How it works

This walks through `hr_assistant.py` from top to bottom.

### 1. Imports

```python
import asyncio
import os
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
```

- **`asyncio`** is Python's built-in library for asynchronous code. AutoGen is built on it.
- **`os`** reads environment variables such as your API key.
- **`load_dotenv`** (from `python-dotenv`) copies the values in your `.env` file into environment variables.
- **`AssistantAgent`** is AutoGen's ready-made agent, which talks to a language model.
- **`OpenAIChatCompletionClient`** is the connection to OpenAI that the agent uses to send prompts and get replies.

### 2. The async `main()` function

```python
async def main() -> None:
```

AutoGen's calls are asynchronous. While a request to OpenAI is in flight, Python could do other work instead of sitting idle. Async calls have to be awaited with `await`, and `await` only works inside an `async def` function. That's why everything lives in `main()` instead of at the top level of the file.

### 3. Loading the settings

```python
load_dotenv()
```

This reads `.env` and makes `OPENAI_API_KEY` and `OPENAI_MODEL` available through `os`. Keeping the key in `.env` means it never appears in your code. Since `.env` is in `.gitignore`, the key also never reaches GitHub.

### 4. The model client

```python
model_client = OpenAIChatCompletionClient(
    model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
    api_key=os.environ["OPENAI_API_KEY"],
)
```

- `os.getenv("OPENAI_MODEL", "gpt-4o-mini")` uses your chosen model, or `gpt-4o-mini` if none is set.
- `os.environ["OPENAI_API_KEY"]` stops the script straight away with a `KeyError` if the key is missing from `.env`.

### 5. The agent

```python
hr_agent = AssistantAgent(
    name="hr_assistant",
    model_client=model_client,
    system_message="You are an HR assistant.",
)
```

- **`name`** is the agent's label. It matters most when several agents talk to each other.
- **`model_client`** is the model this agent uses to think.
- **`system_message`** is the standing instruction that sets the agent's role. The model sees it before every task, so it answers as an HR assistant.

### 6. Running the task

```python
result = await hr_agent.run(
    task=(
        "Write a 5-line job description for a Junior Python Developer. "
        "Put each line on its own line: exactly 5 lines, one sentence "
        "per line, with no title, bullets or numbering."
    )
)
print(result.messages[-1].content)
```

- `hr_agent.run(task=...)` sends the task to the model, with the system message ahead of it.
- `await` pauses here until the reply arrives.
- `result.messages` is the whole conversation: your task first, then the agent's reply. `[-1]` takes the last message, which is the reply, and `.content` is its text.
- The extra wording in the task asks for five separate lines. Without it, the model tends to return one paragraph. The model decides the final format, so a reply can occasionally still differ.

### 7. Cleaning up

```python
try:
    ...
finally:
    await model_client.close()
```

`finally` runs whether the task succeeds or fails, so the connection to OpenAI is always closed properly.

### 8. Starting the program

```python
if __name__ == "__main__":
    asyncio.run(main())
```

- `if __name__ == "__main__"` means this only runs when you start the file directly (`python hr_assistant.py`), not when another file imports it.
- `asyncio.run(main())` starts the event loop that async code needs, runs `main()` to completion, then shuts the loop down.

### The other files

- **`requirements.txt`** lists the packages to install: `autogen-agentchat` for the agent, `autogen-ext[openai]` for the OpenAI connection, and `python-dotenv` for reading `.env`. The AutoGen versions are pinned to 0.7.5, the version this was tested with.
- **`.env.example`** is a template showing which settings `.env` needs, without a real key. You copy it to `.env` and fill it in.

### The overall flow

```
.env → load_dotenv → model client (OpenAI) → AssistantAgent (HR role)
     → run(task) → OpenAI reply → print the last message → close the connection
```
