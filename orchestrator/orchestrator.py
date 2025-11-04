from agency_swarm import Agent

orchestrator = Agent(
    name="Orchestrator",
    description="Leads user conversation and coordinates Data Scout, Trip Planner, and Concierge.",
    instructions="./instructions.md",
    tools_folder="./tools",
    streaming_on=False,
    files_folder="./files",
    model="gpt-4o",
)

