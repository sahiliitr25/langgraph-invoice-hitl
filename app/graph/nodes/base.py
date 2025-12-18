from abc import ABC, abstractmethod
from app.graph.state import InvoiceState

class BaseNode(ABC):
    @abstractmethod
    def run(self, state: InvoiceState) -> InvoiceState:
        pass
