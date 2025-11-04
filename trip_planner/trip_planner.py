from agents import ModelSettings
from agency_swarm import Agent
from openai.types.shared import Reasoning

trip_planner = Agent(
    name="Trip Planner",
    description="Arranges entities into simple itineraries respecting time windows; routing optional later.",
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

