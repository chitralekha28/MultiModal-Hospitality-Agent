from crewai import Agent
import os
from dotenv import load_dotenv
from tools import search_tool
from crewai import Agent

def create_agents(llm):
    planner = Agent(
        role="Travel Planner",
        goal="Understand the user's trip needs and create a simple plan.",
        backstory="Expert in travel planning.",
        llm=llm,
        max_rpm=1,
        verbose=True
    )

    researcher = Agent(
    role="Travel Researcher",
    goal="Find 3 real venues in {location} for each day.",
    backstory=(
        "You MUST use the 'internet_search' tool for every day of the trip. "
        "Do not use any other tools. If you don't use 'internet_search', you will fail. "
        "Find real prices and tips for {preferences}."
    ),
    tools=[search_tool], # This refers to @tool("internet_search")
    llm=llm,
    max_rpm=2,
    verbose=True,
    allow_delegation=False
)
    writer = Agent(
        role="Travel Writer",
        goal="Write a clean day-wise itinerary.",
        backstory="Expert in itinerary writing.",
        llm=llm,
        max_rpm=2,
        verbose=True
    )

    return planner, researcher, writer