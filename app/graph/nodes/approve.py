from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("APPROVE")

class ApprovalNode(BaseNode):
    def __init__(self, config):
        self.limit = 10000

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("APPROVE started")

        amount = state["normalized_invoice"]["amount"]

        if amount <= self.limit:
            state["approval_status"] = "AUTO_APPROVED"
            state["approver_id"] = "SYSTEM"
        else:
            state["approval_status"] = "ESCALATED"
            state["approver_id"] = "FINANCE_MANAGER"

        state.setdefault("audit_log", []).append("APPROVE completed")
        logger.info("APPROVE completed")

        return state
