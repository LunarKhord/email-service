import asyncio
import logging
import json
from aio_pika import IncomingMessage, connect_robust, Channel, Exchange
from configs.connections.rabbit_mq_connection import rabbit_mq_connect, setup_broker_and_queue

async def process_email_message(message: IncomingMessage):
	"""
	The asynchronous function that executes the core logic.
	This is where the incoming payload the email queue will be handled
	"""
	async with message.process(requeue=True):
		pass
