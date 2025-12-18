from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("RECONCILE")

class ReconciliationNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("RECONCILE started")

        amount = state["normalized_invoice"]["amount"]

        state["accounting_entries"] = [
            {"account": "Accounts Payable", "debit": 0, "credit": amount},
            {"account": "Expense", "debit": amount, "credit": 0}
        ]

        state["reconciliation_report"] = {
            "status": "BALANCED",
            "amount": amount
        }

        state.setdefault("audit_log", []).append("RECONCILE completed")
        logger.info("RECONCILE completed")

        return state
