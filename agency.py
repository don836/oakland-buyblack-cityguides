from dotenv import load_dotenv
from agency_swarm import Agency

from orchestrator import orchestrator
from data_scout import data_scout
from trip_planner import trip_planner
from concierge import concierge

import asyncio

load_dotenv()

# do not remove this method, it is used in the main.py file to deploy the agency (it has to be a method)
def create_agency(load_threads_callback=None):
    agency = Agency(
        orchestrator,
        communication_flows=[
            (orchestrator, data_scout),
            (orchestrator, trip_planner),
            (orchestrator, concierge),
            (trip_planner, data_scout),
            (data_scout, trip_planner),
        ],
        name="BuyBlack City Guides – Oakland",
        shared_instructions="shared_instructions.md",
        load_threads_callback=load_threads_callback,
        streaming_on=False,
    )

    return agency

if __name__ == "__main__":
    agency = create_agency()

    # test 1 message
    # async def main():
    #     response = await agency.get_response("Hello, how are you?")
    #     print(response)
    # asyncio.run(main())

    # run in terminal
    agency.terminal_demo()