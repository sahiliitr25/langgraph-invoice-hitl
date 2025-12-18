from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("HITL_DECISION")

class HumanReviewNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("HITL_DECISION started")

        decision = state.get("human_decision")

        if decision == "REJECT":
            state["workflow_status"] = "REQUIRES_MANUAL_HANDLING"
            state.setdefault("audit_log", []).append("Invoice rejected by human")
            return state

        if decision == "ACCEPT":
            state.setdefault("audit_log", []).append("Invoice accepted by human")
            return state

        raise ValueError("Invalid human decision")
