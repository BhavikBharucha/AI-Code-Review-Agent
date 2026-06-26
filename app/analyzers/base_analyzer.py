from abc import ABC, abstractmethod #abc (Abstract Base Class)


class BaseAnalyzer(ABC):
    @abstractmethod
    def analyze(self, code: str, language: str) -> list[dict]:
        """
        Analyze the source code and return a list of issues.
        """
        pass