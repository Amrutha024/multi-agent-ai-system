import streamlit as st
from crewai import Agent, Task, Crew

st.title("🤖 Multi-Agent AI System")

# User input
topic = st.text_input("Enter a topic:", "Artificial Intelligence")

if st.button("Run AI Agents"):

    st.write("🚀 Running agents...")

    # --------- AGENTS ---------
    researcher = Agent(
        role="Researcher",
        goal="Find useful information",
        backstory="Expert researcher",
        llm="ollama/phi"
    )

    writer = Agent(
        role="Writer",
        goal="Explain clearly",
        backstory="Simple writer",
        llm="ollama/phi"
    )

    # --------- TASKS ---------
    task1 = Task(
        description=f"Give a clear and direct definition of {topic}. Do not give advice or extra topics.",
        expected_output="2-3 line definition only",
        agent=researcher
   )

    task2 = Task(
    description=f"Explain ONLY {topic} in simple words with one example. Do not change topic.",
    expected_output="Simple explanation",
    agent=writer
)

    # --------- CREW ---------
    crew = Crew(
        agents=[researcher, writer],
        tasks=[task1, task2]
    )

    result = crew.kickoff()

    # --------- OUTPUT ---------
    st.subheader("🎯 Final Answer:")

    try:
        st.write(result.raw)
    except:
        st.write(result)