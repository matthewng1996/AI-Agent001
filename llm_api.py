from dataclasses import dataclass
import os
from google import genai
from google.genai import types

@dataclass
class Response:
    """Structure the response from LLM calls."""
    content: str = ""
    reasoning: str | None = None
    tool_call: dict | None = None
    metadata: dict | None = None


class LLM:
    def __init__(
            self,
            model: str = "gemini-3.8-flash",
            api_key: str | None = None,
            think: bool = False, #Can be changed to str to specify LOW, MEDIUM, HIGH
            tools: list | None = None,
            ):

        """
        Initialize LLM with given model.
        """
        self.model = model
        self.think = think
        self.tools = tools or []

        #Initialize Gemini client
        self.client = genai.Client(
            api_key=api_key or os.getenv("GEMINI_API_KEY")
        )

    def generate (
            self,
            messages: list[dict],
    ) -> Response:
        
        """
        Generate a response from the LLM given a list of messages.
        """
        system_instruction = None
        contents = []

        for message in messages:
            role = message["role"]
            content = message["content"]

            if role == "system":
                system_instruction = content
                continue

            #Gemini uses "model" instead of "assistance"
            if role == "assistant":
                role = "model"
        
            contents.append(
                types.Content(
                    role=role,
                    parts=[
                        types.Part.from_text(text=content)
                    ],
                )
            )

        # Build Gemini request configuration
        config_args = {
            "system_instruction": system_instruction,
        }

        # Add tools if available
        if self.tools:
            config_args["tools"] = self.tools

        # Add thinking configuration if enabled
        if self.think:
            config_args["thinking_config"] = types.ThinkingConfig(
                thinking_level=self.think.upper()
            )

        config = types.GenerateContentConfig(**config_args)

        #Sending request to Gemini
        response = self.client.models.generate_content(
            model = self.model,
            contents = contents,
            config = config,
        )

        tool_calls = []

        if response.function_calls:
            for call in response.function_calls:
                tool_calls.append({
                    "name": call.name,
                    "arguments": dict(call.args),
                })

        #Format as Response dataclass
        return Response(
            content = response.text or "",
            reasoning = None,
            tool_call = tool_calls or None,
            metadata = None,
        )