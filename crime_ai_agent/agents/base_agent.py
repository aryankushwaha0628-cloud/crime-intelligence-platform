from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """
    Base class for all AI agents.
    """

    @abstractmethod
    def run(self, query: str):
        """
        Execute the agent's task.
        """
        pass