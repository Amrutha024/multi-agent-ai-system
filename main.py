from crewai import Agent, Task, Crew

print("✅ Using FREE local AI model (Ollama)")

# --------- AGENTS ---------
researcher = Agent(
    role="Researcher",
    goal="Find useful information",
    backstory="Expert researcher",
    llm="ollama/phi"   # 🔥 IMPORTANT FIX
)

writer = Agent(
    role="Writer",
    goal="Explain clearly",
    backstory="Simple writer",
    llm="ollama/phi"   # 🔥 IMPORTANT FIX
)

# --------- TASKS ---------
task1 = Task(
    description="Find information about Artificial Intelligence",
    expected_output="give me simple definition\n",
    agent=researcher
)

task2 = Task(
    description="\nExplain AI in simple words",
    expected_output="2 line info",
    agent=writer
)

# --------- CREW ---------
crew = Crew(
    agents=[researcher, writer],
    tasks=[task1, task2]
)

print("🚀 Running FREE AI agents...\n")

result = crew.kickoff()

print("\n🎯 FINAL OUTPUT:\n")
print(result)