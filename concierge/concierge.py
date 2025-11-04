from agency_swarm import Agent

concierge = Agent(
    name="Concierge",
    description="Delivers itinerary artifacts via email.",
    instructions="./instructions.md",
    tools_folder="./tools",
    streaming_on=False,
    files_folder="./files",
    model="gpt-4o",
)

