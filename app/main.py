from fastapi import FastAPI
# from app.apis.reward import router
from app.apis.reward import router

app = FastAPI(title="Reward Decision Service")

app.include_router(router)
