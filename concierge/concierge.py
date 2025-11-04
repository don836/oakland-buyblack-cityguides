from agents import ModelSettings
from agency_swarm import Agent
from openai.types.shared import Reasoning

concierge = Agent(
    name="Concierge",
    description="Delivers itinerary artifacts via email.",
    instructions="./instructions.md",
    tools_folder="./tools",
    streaming_on=False,
    files_folder="./files",
    model="gpt-4o",
    model_settings=ModelSettings(
        reasoning=Reasoning(
            effort="low",
            summary="auto",
        ),
    ),
)

