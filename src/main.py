
from contextlib import asynccontextmanager

from fastapi import FastAPI 
from routes import base, data
from pymongo import AsyncMongoClient
from helpers.config import get_settings


@asynccontextmanager
async def lifespan(app:FastAPI):
    settings = get_settings()

    app.mongo_conn = AsyncMongoClient(settings.MONGODB_URL)
    app.db_client = app.mongo_conn[settings.MONGODB_DATABASE]

    yield 

    await app.mongo_conn_close() 
    

app=FastAPI(lifespan=lifespan)

app.include_router(base.base_rotuer)
app.include_router(data.data_rotuer)





