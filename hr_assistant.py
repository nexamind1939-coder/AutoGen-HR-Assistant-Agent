"""AutoGen HR Assistant Agent.

Creates an AssistantAgent with the system message "You are an HR assistant.",
asks it for a 5-line job description for a Junior Python Developer, and prints
the reply. AutoGen is asyncio-based, so everything lives inside an async main().
"""

import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_core.models import ModelFamily
from autogen_ext.models.anthropic import AnthropicChatCompletionClient


async def main() -> None:
    load_dotenv()  # reads ANTHROPIC_API_KEY from a local .env file, if present

    model_client = AnthropicChatCompletionClient(
        model="claude-opus-5-5",
        api_key=os.environ["ANTHROPIC_API_KEY"],
        # Explicit model_info so AutoGen doesn't need the model in its built-in table.
        model_info={
            "vision": True,
            "function_calling": True,
            "json_output": False,
            "structured_output": False,
            "family": ModelFamily.UNKNOWN,
        },
    )

    hr_agent = AssistantAgent(
        name="hr_assistant",
        model_client=model_client,
        system_message="You are an HR assistant.",
    )

    try:
        result = await hr_agent.run(
            task="Write a 5-line job description for a Junior Python Developer."
        )
        # The last message in the result is the agent's reply.
        print(result.messages[-1].content)
    finally:
        await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())
