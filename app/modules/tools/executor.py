from app.modules.tools.registry import TOOLS


class ToolExecutor:

    @staticmethod
    async def execute(name: str, arguments: dict):

        tool = TOOLS.get(name)

        if tool is None:
            raise Exception(f"Unknown tool {name}")

        return await tool.execute(**arguments)