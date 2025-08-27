from agents import Agent
from my_config.gemini_config import GEMINI_MODEL

helpful_agent = Agent(
    name= "Helpful Agent",
    instructions="You are a helpful FAQ bot.",
    model=GEMINI_MODEL
)