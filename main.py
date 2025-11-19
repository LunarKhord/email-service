from fastapi import FastAPI
from fastapi_mail import FastMail, MessageSchema,ConnectionConfig
from starlette.requests import Request
from starlette.responses import JSONResponse
from pydantic import EmailStr, BaseModel
from typing import List
import logging

from utils.startup import lifespan


app = FastAPI(title="Email Service", lifespan=lifespan)


@app.get("/health")
async def health_check():
    return {"status": "OK"}