import streamlit as st
from crewai import Crew, LLM
from agents import create_agents
from tasks import create_tasks
import os
from dotenv import load_dotenv
import time

load_dotenv()

st.set_page_config(page_title="AI Travel Planner", layout="wide")

st.title("✈️ Multi-Agent Travel Planner")

st.sidebar.header("⚙️ Trip Settings")

days = st.sidebar.slider("Number of Days", 1, 15, 3)
budget = st.sidebar.selectbox(
    "Budget",
    ["Low", "Medium", "High"]
)

preferences = st.sidebar.multiselect(
    "Preferences",
    ["Food", "Nature", "Shopping", "Adventure", "Spiritual"]
)

location = st.text_input("📍 Enter Destination", placeholder="e.g. Indore")

if st.button("🚀 Generate Plan"):
    if not location:
        st.warning("Please enter a location!")
    else:
        input_data = {
            "location": location,
            "days": str(days),
            "budget": budget,
            "preferences": ", ".join(preferences) if preferences else "General sightseeing"
        }

        with st.spinner("🤖 Agents are planning your trip..."):
            llm = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.0,
    max_tokens=2500  
)

            planner, researcher, writer = create_agents(llm)
            tasks = create_tasks(planner, researcher, writer, input_data)


            crew = Crew(
                agents=[planner, researcher, writer],
                tasks=tasks,
                verbose=True,
                process="sequential"
            )

            try:
              
                result = crew.kickoff(inputs=input_data)
                final_plan = str(result)

                st.success("✅ Plan Ready!")
                st.markdown("## 📅 Your Travel Plan")
                st.markdown(final_plan)
                
                st.divider()
                st.subheader("💾 Save Your Itinerary")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.download_button(
                        label="📥 Download as Markdown (.md)",
                        data=final_plan,
                        file_name=f"{location}_itinerary.md",
                        mime="text/markdown",
                        help="Best for keeping tables and formatting"
                    )
                
                with col2:
                    st.download_button(
                        label="📄 Download as Text (.txt)",
                        data=final_plan,
                        file_name=f"{location}_itinerary.txt",
                        mime="text/plain"
                    )

            except Exception as e:
                st.error(f"An error occurred: {e}")
                st.info("Tip: This is often due to API rate limits or tool formatting. Try again in a few seconds.")