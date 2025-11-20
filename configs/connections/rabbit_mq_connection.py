from aio_pika import connect_robust, RobustConnection, Channel
import logging
from fastapi import FastAPI
import asyncio
import sys

# Get custom logger
logger = logging.getLogger(__name__)

# Set the min level for this logger
logger.setLevel(logging.INFO)

# Set a handler
handler = logging.StreamHandler(sys.stdout)

# Define formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
if not logger.handlers: # Prevent adding handlers multiple times on reload
    logger.addHandler(handler)


async def rabbit_mq_connect():
	try:
		logger.info("[INFO]: Attempting to connect to the RabbitMQ Server.")
		RABBIT_MQ_CONNECTION = await connect_robust("amqp://guest:guest@localhost/", client_properties={"connection_name": "Email_Service_Publisher_Consumer"})
		logger.info(f"[INFO]: RabbitMQ Connection URL {RABBIT_MQ_CONNECTION}")
		return RABBIT_MQ_CONNECTION
	except Exception as e:
		raise e

async def setup_broker_and_queue(channel: Channel):
	try:
		# An Exchange meant for receiving incoming messages to the Email Servive
		logger.info("[INFO]: Declaring an Exchange for the Email Service")
		await channel.declare_exchange(name="email.exchange.direct", type="direct", durable=True)

		# A Queue meant for binding to the Email Exchange and buffering incoming message(s)
		logger.info("[INFO]: Declaring a Queue")
		email_queue = await channel.declare_queue(name="email.queue", durable=True)

		# Binding of the Exhcnage to the Queue
		logger.info("[INFO]: Bind queue to exchange")
		await email_queue.bind(exchange="email.exchange.direct", routing_key="email.routing_key")
		logger.info("[INFO]: Queue was bind to an Exchange")

		return email_queue

	except Exception as e:
		raise e