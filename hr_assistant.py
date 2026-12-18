"""AutoGen HR Assistant Agent.

Creates an AssistantAgent with the system message "You are an HR assistant.",
asks it for a 5-line job description for a Junior Python Developer, and prints
the reply. AutoGen is asyncio-based, so everything lives inside an async main().
"""

import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient


async def main() -> None:
    load_dotenv()  # reads OPENAI_API_KEY and OPENAI_MODEL from a local .env file

    model_client = OpenAIChatCompletionClient(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        api_key=os.environ["OPENAI_API_KEY"],
    )

    hr_agent = AssistantAgent(
        name="hr_assistant",
        model_client=model_client,
        system_message="You are an HR assistant.",
    )

    try:
        result = await hr_agent.run(
            task=(
                "Write a 5-line job description for a Junior Python Developer. "
                "Put each line on its own line: exactly 5 lines, one sentence "
                "per line, with no title, bullets or numbering."
            )
        )
        # The last message in the result is the agent's reply.
        print(result.messages[-1].content)
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
