from fastapi import FastAPI
from app.api.human_review import router
from app.db.repository import init_db

init_db()
app = FastAPI()
app.include_router(router, prefix="/human-review")
