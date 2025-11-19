from contextlib import asynccontextmanager
from fastapi import FastAPI
import logging
from configs.connections.rabbit_mq_connection import rabbit_mq_connect

logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
	try:
		logger.info("[INFO]: Attempting to connect to RabbitMQ during FastAPI startup")
		await rabbit_mq_connect()
	except Exception as e:
		raise e
	yield