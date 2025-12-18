from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.bigtool.picker import BigtoolPicker
from app.mcp.atlas_client import AtlasClient
from app.utils.logger import get_logger

logger = get_logger("UNDERSTAND")

class OcrNlpNode(BaseNode):
    def __init__(self, config):
        self.bigtool = BigtoolPicker()
        self.atlas = AtlasClient()

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("UNDERSTAND started")

        attachments = state["invoice_payload"].get("attachments", [])
        ocr_tool = self.bigtool.select("ocr", {"attachments": attachments})

        text = self.atlas.run_ocr(ocr_tool, attachments)

        state["parsed_invoice"] = {
            "invoice_text": text,
            "parsed_line_items": state["invoice_payload"]["line_items"],
            "detected_pos": ["PO-1"],
            "currency": state["invoice_payload"]["currency"],
            "parsed_dates": {
                "invoice_date": state["invoice_payload"]["invoice_date"],
                "due_date": state["invoice_payload"]["due_date"]
            }
        }

        state.setdefault("audit_log", []).append("UNDERSTAND completed")
        logger.info("UNDERSTAND completed")

        return state
