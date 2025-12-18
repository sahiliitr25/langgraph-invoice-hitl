from typing import TypedDict, Dict, Any, List, Optional

class InvoiceState(TypedDict, total=False):
    invoice_payload: Dict[str, Any]

    raw_id: str
    ingest_ts: str
    validated: bool

    parsed_invoice: Dict[str, Any]

    vendor_profile: Dict[str, Any]
    normalized_invoice: Dict[str, Any]
    flags: Dict[str, Any]

    matched_pos: List[Dict[str, Any]]
    matched_grns: List[Dict[str, Any]]
    history: List[Dict[str, Any]]

    match_score: float
    match_result: str
    tolerance_pct: float
    match_evidence: Dict[str, Any]

    hitl_checkpoint_id: Optional[str]
    paused_reason: Optional[str]
    human_decision: Optional[str]
    reviewer_id: Optional[str]

    accounting_entries: List[Dict[str, Any]]
    reconciliation_report: Dict[str, Any]

    approval_status: str
    approver_id: Optional[str]

    posted: bool
    erp_txn_id: str
    scheduled_payment_id: str

    notify_status: Dict[str, Any]

    final_payload: Dict[str, Any]
    audit_log: List[str]

    workflow_status: str

