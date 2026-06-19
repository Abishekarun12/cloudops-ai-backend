"""
=========================================================
CloudOps AI

Tool Declaration Builder

Converts registered tools into Gemini/OpenAI tool
definitions.

=========================================================
"""

from google.genai.types import Tool, FunctionDeclaration

from app.modules.tools.registry import TOOLS


class ToolDeclarationBuilder:

    @staticmethod
    def build():

        declarations = []

        for tool in TOOLS.values():

            schema = tool.schema()

            declarations.append(
                FunctionDeclaration(
                    name=schema["name"],
                    description=schema["description"],
                    parameters=schema["parameters"],
                )
            )

        return [
            Tool(
                function_declarations=declarations
            )
        ]