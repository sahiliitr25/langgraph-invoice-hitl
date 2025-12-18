from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.mcp.atlas_client import AtlasClient
from app.utils.logger import get_logger

logger = get_logger("NOTIFY")

class NotifyNode(BaseNode):
    def __init__(self, config):
        self.atlas = AtlasClient()

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("NOTIFY started")

        vendor = state["vendor_profile"]["normalized_name"]

        vendor_status = self.atlas.send_notification(
            "sendgrid", vendor, "Invoice processed"
        )

        finance_status = self.atlas.send_notification(
            "sendgrid", "finance_team", "Invoice posted"
        )

        state["notify_status"] = {
            "vendor": vendor_status,
            "finance": finance_status
        }

        state.setdefault("audit_log", []).append("NOTIFY completed")
        logger.info("NOTIFY completed")

        return state
