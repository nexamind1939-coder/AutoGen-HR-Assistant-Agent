# AutoGen HR Assistant Agent

An AutoGen `AssistantAgent` whose system message is "You are an HR assistant." The script asks it to write a 5-line job description for a Junior Python Developer and prints the reply. AutoGen runs on asyncio, so the script is built around an `async def main()` started with `asyncio.run(main())` rather than plain top-level code.

The agent uses Claude (`claude-opus-5-5`) through AutoGen's Anthropic model client.

## Setup

1. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and put your Anthropic API key in it:

   ```
   ANTHROPIC_API_KEY=your-anthropic-api-key-here
   ```

   `.env` is listed in `.gitignore`, so your key won't be committed.

## Run

```
python hr_assistant.py
```

The script prints the agent's job description.

## Note on versions

`requirements.txt` pins `anthropic<1.0`. AutoGen 0.7.5 always sends a `temperature` argument, and the Anthropic Python SDK rejects it from version 1.0 onward, so a newer SDK makes the script fail with `TypeError: ... unexpected keyword argument 'temperature'`.
