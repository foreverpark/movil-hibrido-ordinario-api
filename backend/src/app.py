from contextlib import asynccontextmanager

from fastapi import FastAPI
from beanie import init_beanie
from pymongo import AsyncMongoClient
from starlette.middleware.cors import CORSMiddleware

from backend.config import CONFIG
from backend.models.user import User
from backend.models.member import Member
from backend.models.team import Team
from backend.models.organization import Organization

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = AsyncMongoClient(CONFIG.mongo_uri)
    app.db = client[CONFIG.mongo_db]
    await init_beanie(app.db, document_models=[User, Member, Team, Organization])
    print("Startup complete")
    yield
    print("Shutdown complete")

app = FastAPI(
    title="OrgVerho API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)