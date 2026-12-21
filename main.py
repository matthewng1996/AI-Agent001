from agent import Agent, LLM

# Initialise the LLM
llm = LLM(model="gemma4:e4b")

# Initialise the agent and pass the LLM
agent = Agent(llm)

# Send a task to the agent
response = agent.run("Hi! How are you?")

# Print the response
print(response)