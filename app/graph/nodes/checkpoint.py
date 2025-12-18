import uuid
from app.graph.nodes.base import BaseNode
from app.graph.state import InvoiceState
from app.db.session import SessionLocal
from app.db.models import Checkpoint
from app.utils.logger import get_logger

logger = get_logger("CHECKPOINT_HITL")

class CheckpointNode(BaseNode):
    def __init__(self, config):
        self.config = config

    def run(self, state: InvoiceState) -> InvoiceState:
        logger.info("CHECKPOINT_HITL started")

        # ✅ IF human decision already exists, DO NOT pause again
        if state.get("human_decision"):
            logger.info("Human decision present, skipping checkpoint pause")
            return state

        checkpoint_id = str(uuid.uuid4())
        db = SessionLocal()

        try:
            cp = Checkpoint(
                checkpoint_id=checkpoint_id,
                status="PAUSED"
            )
            cp.serialize(state)
            db.add(cp)
            db.commit()
        finally:
            db.close()

        state["hitl_checkpoint_id"] = checkpoint_id
        state["paused_reason"] = "MATCH_FAILED"

        logger.info(f"Workflow paused at checkpoint {checkpoint_id}")

        # ❗ Pause ONLY the first time
        raise RuntimeError("WORKFLOW_PAUSED_FOR_HUMAN_REVIEW")
