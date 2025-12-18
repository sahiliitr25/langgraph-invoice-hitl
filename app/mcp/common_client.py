class CommonClient:
    def normalize_vendor(self, name: str):
        return name.upper().strip()

    def compute_flags(self, invoice: dict):
        return {
            "missing_info": [],
            "risk_score": 0.2 if invoice["amount"] < 10000 else 0.7
        }
