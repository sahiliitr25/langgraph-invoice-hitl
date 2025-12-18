from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.mcp.common_client import CommonClient
from app.utils.logger import get_logger

logger = get_logger("PREPARE")

class NormalizeEnrichNode(BaseNode):
    def __init__(self, config):
        self.common = CommonClient()

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("PREPARE started")

        invoice = state["invoice_payload"]

        normalized_vendor = self.common.normalize_vendor(invoice["vendor_name"])

        state["vendor_profile"] = {
            "normalized_name": normalized_vendor,
            "tax_id": invoice.get("vendor_tax_id"),
            "enrichment_meta": {"source": "vendor_db"}
        }

        state["normalized_invoice"] = {
            "amount": invoice["amount"],
            "currency": invoice["currency"],
            "line_items": invoice["line_items"]
        }

        state["flags"] = self.common.compute_flags(invoice)

        state.setdefault("audit_log", []).append("PREPARE completed")
        logger.info("PREPARE completed")

        return state
