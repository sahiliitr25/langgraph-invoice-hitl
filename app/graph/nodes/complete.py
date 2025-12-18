from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("COMPLETE")

class CompleteNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("COMPLETE started")

        state["final_payload"] = {
            "invoice_id": state["invoice_payload"]["invoice_id"],
            "status": "COMPLETED",
            "erp_txn_id": state.get("erp_txn_id"),
            "payment_id": state.get("scheduled_payment_id")
        }

        state["workflow_status"] = "COMPLETED"
        state.setdefault("audit_log", []).append("WORKFLOW COMPLETED")

        logger.info("COMPLETE completed")
        return state
