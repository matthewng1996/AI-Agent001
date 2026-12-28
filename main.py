#from agent_api import Agent, LLM
from agent import Agent, LLM, Trajectory
from trajectory import Trajectory
from utils import TrajectoryViewer

# Initialise the LLM
"""
#API - Gemini Cloud
"""
"""
llm = LLM(
    model = "gemini-3.8-flash"
)
"""

"""
Local models
"""
llm = LLM(model="gemma4:e4b") #Reasoning LLM
#llm = LLM(model="gemma3:12b", temperature=1) #This model has no native thinking nor tool calls

trajectory = Trajectory()

# Initialise the agent and pass the LLM
agent = Agent(
        llm = llm, 
        trajectory = trajectory
    )

# Send a task to the agent
response = agent.run("I saw 6 flamingos. 2 flew away. 1 hid behind a tree. How many can I see? Let's think step by step.")

#View trajectory
viewer = TrajectoryViewer(agent.trajectory)
viewer.save_html("output.html")

# Print the response
print(response)