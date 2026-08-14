from fastapi import FastAPI
from database import Base, engine
from routers.router import router

Base.metadata.create_all(engine)
app = FastAPI()
app.include_router(router)