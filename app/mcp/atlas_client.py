class AtlasClient:
    def run_ocr(self, tool, attachments):
        return "Extracted invoice text"

    def fetch_po(self, tool, vendor):
        return [{"po_id": "PO-1", "amount": 9500}]

    def fetch_grn(self, tool):
        return [{"grn_id": "GRN-1"}]

    def fetch_history(self, tool, vendor):
        return [{"invoice_id": "OLD-1"}]

    def send_notification(self, tool, target, message):
        return {"status": "SENT"}
