from agents import ModelSettings
from agency_swarm import Agent
from openai.types.shared import Reasoning

data_scout = Agent(
    name="Data Scout",
    description="Discovers and verifies Black-owned businesses from curated CSV and Google Places fallback.",
    instructions="./instructions.md",
    tools_folder="./tools",
    streaming_on=False,
    files_folder="./files",
    model="gpt-4o",
    model_settings=ModelSettings(
        reasoning=Reasoning(
            effort="medium",
            summary="auto",
        ),
    ),
)

