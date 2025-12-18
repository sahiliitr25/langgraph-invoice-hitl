from app.db.session import engine
from app.db.models import Base

def init_db():
    """
    Initialize database tables.
    Creates tables if they do not exist.
    """
    Base.metadata.create_all(bind=engine)
