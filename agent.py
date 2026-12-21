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

import json
import urllib.request
from dataclasses import dataclass

@dataclass
class Response:
    """Structured response from LLM calls."""
    content: str = ""
    reasoning: str | None = None
    tool_call: dict | None = None
    metadata: dict | None = None


class LLM:
    def __init__(
            self,
            model: str,
            base_url: str = "http://localhost:11434/v1",
            api_key: str = "no_key",
            think: bool = False,
            ):

        """
        Initialize LLM with given model.
        """
        self.model = model
        self.base_url = base_url
        self.api_key = api_key
        self.think = think

    def generate (
            self,
            messages: list[dict],
            tools: list | None = None
    ) -> Response:
        
        """
        Generate a response from the LLM given a list of messages.
        """
        #Build request body
        body = {
            "model" : self.model,
            "messages" : messages,
        }

        #Tools and Reasoning
        if tools:
            body["tools"] = tools
        if not self.think:
            body["reasoning_effort"] = "none"

        #POST request to the OpenAI-compatible /chat/completions endpoint
        request = urllib.request.Request (
            f"{self.base_url}/chat/completions",
            data = json.dumps(body).encode(),
            headers = {"Content-Type" : "applicatiion/json",
                        "Authorization" : f"Bearer {self.api_key}",
            },
        )
        with urllib.request.urlopen(request) as response:
            data = json.loads(response.read())

        #Extract message, tool_call and metadata
        message = data["choices"][0]["message"]
        tool_calls = message.get("tool_calls")
        tool_call = tool_calls[0] if tool_calls else None
        metadata = {
            "model" : data["model"],
            "prompt_tokens" : data["usage"]["prompt_tokens"],
            "completion_tokens" : data["usage"]["completion_tokens"],
        }

        #Format as Response dataclass
        return Response(
            content = message.get("content"),
            reasoning = message.get("reasoning"),
            tool_call = tool_call,
            metadata = metadata
        )