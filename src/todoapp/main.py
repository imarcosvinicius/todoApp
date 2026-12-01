from contextlib import asynccontextmanager

from fastapi import FastAPI

from todoapp.database import engine, Base
from todoapp.routers import auth, todos


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(router=auth.router)
app.include_router(router=todos.router)
