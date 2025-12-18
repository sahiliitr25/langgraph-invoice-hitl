import json
from langgraph.graph import StateGraph, END
from app.graph.state import InvoiceState
from app.graph.nodes import NODE_REGISTRY

def build_graph(path):
    workflow = json.load(open(path))
    stages = workflow["stages"]

    graph = StateGraph(InvoiceState)

    for stage in stages:
        node = NODE_REGISTRY[stage["agent"]](stage)
        graph.add_node(stage["id"], node.run)

    for i in range(len(stages) - 1):
        graph.add_edge(stages[i]["id"], stages[i + 1]["id"])

    graph.add_conditional_edges(
        "MATCH_TWO_WAY",
        lambda s: s["match_result"],
        {"MATCHED": "RECONCILE", "FAILED": "CHECKPOINT_HITL"}
    )

    graph.add_edge("HITL_DECISION", "RECONCILE")
    graph.add_edge("COMPLETE", END)
    graph.set_entry_point("INTAKE")

    return graph.compile()
