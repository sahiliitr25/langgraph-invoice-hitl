from sqlalchemy import Column, String, Text
from sqlalchemy.ext.declarative import declarative_base
import json

Base = declarative_base()

class Checkpoint(Base):
    __tablename__ = "checkpoints"
    checkpoint_id = Column(String, primary_key=True)
    state_blob = Column(Text)
    status = Column(String)

    def serialize(self, state):
        self.state_blob = json.dumps(state)

    def deserialize(self):
        return json.loads(self.state_blob)
