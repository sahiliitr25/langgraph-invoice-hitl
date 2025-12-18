import yaml
from app.utils.logger import get_logger

logger = get_logger("Bigtool")

class BigtoolPicker:
    def __init__(self):
        with open("app/bigtool/pools.yaml") as f:
            self.pools = yaml.safe_load(f)

    def select(self, capability: str, context: dict):
        tool = self.pools[capability][0]
        logger.info(f"Selected tool {tool} for capability {capability}")
        return tool
