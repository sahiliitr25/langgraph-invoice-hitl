from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.bigtool.picker import BigtoolPicker
from app.mcp.atlas_client import AtlasClient
from app.utils.logger import get_logger

logger = get_logger("RETRIEVE")

class ErpFetchNode(BaseNode):
    def __init__(self, config):
        self.bigtool = BigtoolPicker()
        self.atlas = AtlasClient()

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("RETRIEVE started")

        vendor = state["vendor_profile"]["normalized_name"]
        erp_tool = self.bigtool.select("erp_connector", {"vendor": vendor})

        state["matched_pos"] = self.atlas.fetch_po(erp_tool, vendor)
        state["matched_grns"] = self.atlas.fetch_grn(erp_tool)
        state["history"] = self.atlas.fetch_history(erp_tool, vendor)

        state.setdefault("audit_log", []).append("RETRIEVE completed")
        logger.info("RETRIEVE completed")

        return state
