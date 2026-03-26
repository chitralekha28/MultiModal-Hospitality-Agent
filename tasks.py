from crewai import Task

def create_tasks(planner, researcher, writer, inputs):
   
    
    plan_task = Task(
        description=(
            "Plan a {days}-day trip to {location} with a focus on: {preferences}. "
            "The budget is {budget}. Define a unique theme for each day "
            "that strictly aligns with the chosen preferences ({preferences}). "
            "Do not suggest general spots; if 'Shopping' is selected, themes must be shopping-centric."
        ),
        agent=planner,
        expected_output="A list of Day numbers and their corresponding themes only."
    )

    research_task = Task(
        description=(
            "Find 3 real-world venues in {location} for each day's theme. "
            "The venues MUST be relevant to {preferences} and fit a {budget} budget. "
            "Format: [Name] | [Entry Fee in INR] | [One unique 5-word tip]."
        ),
        agent=researcher,
        context=[plan_task],
        expected_output="Short bullet points of real locations and costs."
    )
    
    write_task = Task(
        description=(
            "Create the final itinerary for the trip to {location}. "
            "For EACH day, provide: "
            "1. A '## Day X: Theme' header. "
            "2. A brief 2-sentence intro. "
            "3. A small markdown table: | Session | Activity | Tip | Cost | "
            "Use ONLY the data provided by the researcher. Use '---' between days."
        ),
        agent=writer,
        context=[research_task], 
        expected_output="A sectioned travel guide with mini-tables."
    )

    return [plan_task, research_task, write_task]