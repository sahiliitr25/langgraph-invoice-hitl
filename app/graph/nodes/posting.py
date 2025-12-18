import uuid
from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("POSTING")

class PostingNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("POSTING started")

        state["posted"] = True
        state["erp_txn_id"] = f"ERP-{uuid.uuid4().hex[:8]}"
        state["scheduled_payment_id"] = f"PAY-{uuid.uuid4().hex[:8]}"

        state.setdefault("audit_log", []).append("POSTING completed")
        logger.info("POSTING completed")

        return state
