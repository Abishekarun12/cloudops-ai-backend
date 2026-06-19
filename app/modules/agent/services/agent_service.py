"""
=========================================================
CloudOps AI

Agent Service

=========================================================
"""

from google.genai.types import (
    Content,
    Part,
)

from app.modules.ai.factory import AIProviderFactory
from app.modules.tools.declarations import ToolDeclarationBuilder
from app.modules.tools.executor import ToolExecutor


class AgentService:

    async def chat(
        self,
        provider: str,
        model: str,
        message: str,
        system_prompt: str | None = None,
    ):

        provider_instance = AIProviderFactory.get_provider(provider)

        tools = ToolDeclarationBuilder.build()

        response = await provider_instance.chat(
            message=message,
            model=model,
            system_prompt=system_prompt,
            tools=tools,
        )

        candidate = response.candidates[0]

        parts = candidate.content.parts

        if not parts:
            return response.text

        function_call = getattr(parts[0], "function_call", None)

        if not function_call:
            return response.text

        tool_name = function_call.name

        arguments = dict(function_call.args)

        tool_result = await ToolExecutor.execute(
            tool_name,
            arguments,
        )

        follow_up_contents = [
            Content(
                role="user",
                parts=[
                    Part(text=message),
                ],
            ),
            Content(
                role="model",
                parts=[
                    Part(
                        function_call=function_call,
                    )
                ],
            ),
            Content(
                role="tool",
                parts=[
                    Part.from_function_response(
                        name=tool_name,
                        response={
                            "result": tool_result,
                        },
                    )
                ],
            ),
        ]

        final_response = await provider_instance.chat(
            message=message,
            model=model,
            system_prompt=system_prompt,
            tools=tools,
            contents=follow_up_contents,
        )

        return final_response.text