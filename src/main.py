from fastapi import FastAPI 
from dotenv import load_dotenv 
from routes import base, data


app=FastAPI()

app.include_router(base.base_rotuer)
app.include_router(data.data_rotuer)





