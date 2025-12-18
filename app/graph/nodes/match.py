from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.utils.logger import get_logger

logger = get_logger("MATCH_TWO_WAY")

class TwoWayMatcherNode(BaseNode):
    def __init__(self, config):
        self.threshold = 0.9

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("MATCH_TWO_WAY started")

        invoice_amount = state["normalized_invoice"]["amount"]
        po_amount = state["matched_pos"][0]["amount"]

        diff_pct = abs(invoice_amount - po_amount) / po_amount
        score = round(1 - diff_pct, 2)

        state["match_score"] = score
        state["tolerance_pct"] = round(diff_pct * 100, 2)
        state["match_result"] = "MATCHED" if score >= self.threshold else "FAILED"
        state["match_evidence"] = {
            "invoice_amount": invoice_amount,
            "po_amount": po_amount
        }

        state.setdefault("audit_log", []).append("MATCH_TWO_WAY completed")
        logger.info(f"MATCH_TWO_WAY completed with result={state['match_result']}")

        return state
