from langchain_groq import ChatGroq
from crewai import Crew, LLM
from agents import create_agents
from tasks import create_tasks
import os
import time
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7,
    max_tokens=300
)

def safe_kickoff(crew, inputs): 
    for i in range(3):
        try:
            return crew.kickoff(inputs=inputs) 
        except Exception as e:
            if "rate_limit" in str(e).lower():
                wait = 6 + i * 3
                print(f"⚠️ Retrying in {wait}s...")
                time.sleep(wait)
            else:
                raise e
def run():
  
    destination = input("Where are you going? ")
    days = input("How many days? ")
    preferences = input("Interests (e.g. Shopping, Food, Adventure): ")
    budget = input("Budget (Low/Medium/High): ")

 
    inputs = {
        'destination': destination,
        'days': days,
        'preferences': preferences,
        'budget': budget
    }

    planner, researcher, writer = create_agents(llm)
    
   
    tasks = create_tasks(planner, researcher, writer, inputs)

    crew = Crew(
        agents=[planner, researcher, writer],
        tasks=tasks,
        verbose=True
    )

 
    result = safe_kickoff(crew, inputs) 

    print("\nFINAL OUTPUT:\n")
    print(result)