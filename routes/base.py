from fastapi import FastAPI, APIRouter 
import os 


base_rotuer = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)

@base_rotuer.get("/")
async def welcome():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")
    return {
        "APP_NAME":app_name,
        "APP_VERSION":app_version
    }
