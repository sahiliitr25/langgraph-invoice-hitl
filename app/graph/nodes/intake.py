import uuid
from datetime import datetime
from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("INTAKE")

class IngestNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("INTAKE started")

        invoice = state["invoice_payload"]

        required = ["invoice_id", "vendor_name", "amount", "currency"]
        for field in required:
            if field not in invoice:
                raise ValueError(f"Missing required field: {field}")

        state["raw_id"] = str(uuid.uuid4())
        state["ingest_ts"] = datetime.utcnow().isoformat()
        state["validated"] = True

        state.setdefault("audit_log", []).append("INTAKE completed")
        logger.info("INTAKE completed")

        return state
