# agents.py
import os
from google.adk.agents import LlmAgent, SequentialAgent
from .instruction import (
    BESTSELLER,
    CHAT_INSTRUCTION,
    INTENT_INSTRUCTION,
    MENU_TEXT,
    MOOD_MAP,
    SHOP_NAME,
    SPECIAL_LINE,
)

MODEL = "gemini-3.5-flash-lite"




intent_agent = LlmAgent(
    name="IntentAgent",
    model=MODEL,
    instruction=INTENT_INSTRUCTION,
    output_key="intent"
)

chat_agent = LlmAgent(
    name="ChatAgent",
    model=MODEL,
    instruction=CHAT_INSTRUCTION,
    output_key="chat_reply"
)


root_agent = SequentialAgent(
    name="CoffeeChatAgent",
    description="Intent -> Chat conversational flow for CoffeeForYou",
    sub_agents=[
        intent_agent,
        chat_agent
    ]
)


