import asyncio
import json
import logging
import os, sys
from aio_pika import connect_robust, Message, DeliveryMode, ExchangeType, Channel
from typing import Dict

# --- CONFIGURATION CONSTANTS (Matches your worker/setup files) ---
RABBITMQ_URL = "amqp://guest:guest@localhost/"
EMAIL_EXCHANGE_NAME = "email.exchange.direct"
VERIFICATION_ROUTING_KEY = "email.routing_key"
# -----------------------------------------------------------------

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


async def publish_email(connection_url: str, exchange_name: str, routing_key: str, payload: Dict):
	"""
	Connects to RabbitMQ And Publish the message to the right exchange using the routing key of the queue
	"""
	try:
		connection = await connect_robust(connection_url)
		logger.info("[INFO]: Connection Established")

		# An AsyncContext manager for cleanup handling
		async with connection:
			# Create a channel
			channel = await connection.channel()

			# Declare the Exchange Idempotent: safe to run multiple times
			# This ensure the Exchange already exists before proceeding to publish
			email_exchange = await channel.declare_exchange(
				name=exchange_name,
				type=ExchangeType.DIRECT,
				durable=True
				)
			logger.info(f"Exchange {exchange_name} declared.")

			# Serialize the payload to bytes
			message_body = json.dumps(payload).encode()

			message = Message(
				body=message_body,
				content_type="application/json",
				delivery_mode=DeliveryMode.PERSISTENT
				)

			# Publish the message to the Exchange with the routing key
			await email_exchange.publish(message, routing_key=routing_key)
			logger.info(f" [x] Sent message to Exchange '{exchange_name}' with key '{routing_key}'.")
			logger.info(f" Payload: {payload}")
	except Exception as e:
		logger.error(f"An error occured during publishing: {e}")
		raise


if __name__ == "__main__":
	# The sample data you want to send to your worker
	sample_payload = {
		"recipient": "test_user@example.com",
		"template": "verification_email",
		"user_id": 12345
	}
	simple_payload = {
		"user_id": "3290fu039j09uf90wu3",
		"template_code": "Axds2",
		"variables":{"name":"DrakeOLoser"},
		"request_id": "23d212",
		"priority": 0
}
	try:
		asyncio.run(
			publish_email(
				connection_url=RABBITMQ_URL,
				exchange_name=EMAIL_EXCHANGE_NAME,
				routing_key=VERIFICATION_ROUTING_KEY,
				payload=simple_payload
				)
			)
	except KeyboardInterrupt:
		logger.info("Producer stopped manually.")
	except Exception as e:
		logger.error(f"Fatal error during execution: {e}")