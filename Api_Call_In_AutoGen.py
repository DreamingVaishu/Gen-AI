
'''
this is a basic example of using the AutoGen framework with OpenRouter's GPT-4o model.
It demonstrates how to set up an assistant agent that can respond to user prompts.
'''

from urllib import response

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
import os
import dotenv
import asyncio

dotenv.load_dotenv()
routerapikey = os.environ["ROUTER_API_KEY"]

model_client = OpenAIChatCompletionClient(
    model="openai/gpt-4o",
    api_key=routerapikey, 
    base_url="https://openrouter.ai/api/v1",
    max_tokens=1000,
    model_info={
        "vision": True,
        "function_calling": True,
        "json_output": True,
        "structured_output": True,
        "family": "gpt-4o",
    },
)

Assistant = AssistantAgent(
    name="Assistant",
    system_message="You are a helpful assistant.",
    model_client=model_client
)

prompt = input("Enter your prompt: ")

# async def main():
#     response = await Assistant.run(task=prompt)
#     print(response.messages[0].content)
#     print(response.messages[1].content)

while True:
    prompt = input("Enter your prompt:")

    async def main():
        response = await Assistant.run(task=prompt)
        print(response.messages[0].content)
        print(response.messages[1].content)

    if prompt.lower() == "exit":
        break

    asyncio.run(main())