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
