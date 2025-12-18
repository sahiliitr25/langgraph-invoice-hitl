from .intake import IngestNode
from .understand import OcrNlpNode
from .prepare import NormalizeEnrichNode
from .retrieve import ErpFetchNode
from .match import TwoWayMatcherNode
from .checkpoint import CheckpointNode
from .hitl_decision import HumanReviewNode
from .reconcile import ReconciliationNode
from .approve import ApprovalNode
from .posting import PostingNode
from .notify import NotifyNode
from .complete import CompleteNode

NODE_REGISTRY = {
    "IngestNode": IngestNode,
    "OcrNlpNode": OcrNlpNode,
    "NormalizeEnrichNode": NormalizeEnrichNode,
    "ErpFetchNode": ErpFetchNode,
    "TwoWayMatcherNode": TwoWayMatcherNode,
    "CheckpointNode": CheckpointNode,
    "HumanReviewNode": HumanReviewNode,
    "ReconciliationNode": ReconciliationNode,
    "ApprovalNode": ApprovalNode,
    "PostingNode": PostingNode,
    "NotifyNode": NotifyNode,
    "CompleteNode": CompleteNode,
}
