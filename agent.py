from llm import LLM

class Agent:
    """
    basic agent - to be extended for other use cases in future
    also, for educational practice only.
    """

    def __init__(self, llm: LLM):
        self.llm = llm 
        self.memory = None #Make the agent stateful - able to remember context and previous interactions
        self.tools = None #Allow agents to interact with digital environment
        self.planner = None #Plan and reflect - break down tasks into smaller actionable steps

    def run (self, task: str) -> str:
        return self._step(task)

    def _step(self, task: str) -> str:
        response = self.llm.generate(
            messages=[
                {"role": "user", "content": task}
            ]
        )
        return response.content

    def _execute_action(self, action: str) -> str:
        return f'Executed action: {action}'