from fastapi import APIRouter
from app.db.session import SessionLocal
from app.db.models import Checkpoint
from app.graph.builder import build_graph
from app.config.settings import settings

router = APIRouter()

@router.get("/pending")
def pending():
    db = SessionLocal()
    cps = db.query(Checkpoint).filter_by(status="PAUSED").all()
    return [{"checkpoint_id": c.checkpoint_id} for c in cps]

@router.post("/decision")
def decide(payload: dict):
    db = SessionLocal()
    cp = db.query(Checkpoint).get(payload["checkpoint_id"])
    state = cp.deserialize()
    state["human_decision"] = payload["decision"]
    cp.status = "RESUMED"
    db.commit()

    graph = build_graph(settings.WORKFLOW_PATH)
    return graph.invoke(state)
