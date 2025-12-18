import json
from app.graph.builder import build_graph
from app.config.settings import settings

graph = build_graph(settings.WORKFLOW_PATH)
invoice = json.load(open("demo/sample_invoice.json"))

try:
    graph.invoke({"invoice_payload": invoice})
except RuntimeError:
    print("Workflow paused for HITL")
