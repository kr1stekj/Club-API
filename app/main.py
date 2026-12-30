from contextlib import asynccontextmanager

from fastapi import FastAPI
import uvicorn

from app.database.database import Base, engine, SessionLocal
from app.database.seed import seed_plans
from app.routers import clients, memberships, plans, visits


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_plans(db)
    finally:
        db.close()
    yield


app = FastAPI(title="API", version="1.0.0", lifespan=lifespan)

app.include_router(plans.router)
app.include_router(clients.router)
app.include_router(memberships.router)
app.include_router(visits.router)


@app.get("/", tags=["root"])
def root():
    return {"message": "API is running", "docs": "/docs"}


if __name__ == '__main__':
    uvicorn.run("app.main:app", reload=True)