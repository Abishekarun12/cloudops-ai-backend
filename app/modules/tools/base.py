from abc import ABC, abstractmethod


class BaseTool(ABC):

    name: str
    description: str

    @abstractmethod
    async def execute(self, **kwargs):
        pass

    @abstractmethod
    def schema(self):
        pass