import asyncio
import logging
import json
import sys
import os
from aio_pika import IncomingMessage, connect_robust, Channel, Exchange
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from configs.connections.rabbit_mq_connection import rabbit_mq_connect, setup_broker_and_queue



# Configure the logger for the worker process
logger = logging.getLogger("EmailWorker")
logger.setLevel(logging.INFO)



# Set a handler
handler = logging.StreamHandler(sys.stdout)


# Define formatter
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
if not logger.handlers: # Prevent adding handlers multiple times on reload
    logger.addHandler(handler)





async def process_email_message(message: IncomingMessage):
	"""
	An Asynchronous function that executes the core logic.
	This is where incoming payload to the email queue will be handled
	"""
	async with message.process(requeue=True):
		try:
			# Decode and Deserialize the payload
			payload = json.loads(message.body.decode())
			print(type(payload))
			logger.info(f"[INFO]: Payload Received {payload}")
		except json.JSONDecodeError:
			logger.error(f" [ERROR] Failed to decode message body: {message.body}")
		except Exception as e:
			raise e




async def start_email_consumer():
	"""
	An Asynchronous function that executes connection logic.
	And pass the messages to the processing function
	"""
	try:
		# Receive connection string from a RabbitMQ Connection
		RABBIT_MQ_CONNECTION = await rabbit_mq_connect()

		async with RABBIT_MQ_CONNECTION:
			# Create a channel from the RabbitMQ Connection
			CHANNEL = await RABBIT_MQ_CONNECTION.channel()
			logger.info(" [INFO]: Channel created.")

			# Set QoS(Quality of Service)
			# Consumer will not receive a new message until it acknowledges the current one.
			await CHANNEL.set_qos(prefetch_count=10)
			logger.info("[INFO]: QoS Setup.")

			# Setup broker components (Queue, Exchange, Binding)
			email_queue = await setup_broker_and_queue(CHANNEL)

			# Begin the consumption
			await email_queue.consume(process_email_message)
			logger.info(" [*] Email Worker is listening for tasks. To Exit: Press CTRL+C ")

			# Keep the event loop running indefinately
			await asyncio.Future()
	except Exception as e:
		logger.error(f" [FATAL] Worker terminated due to connection error: {e}")


if __name__ == "__main__":
	try:
		logger.info("[*]: Worker Process Started.")
		asyncio.run(start_email_consumer())
	except KeyboardInterrupt:
		logger.info("[STOP]: Worker process interrupted.")
	except Exception as e:
		logger.error(f"[ERROR]: Worker shut down due to unhadled error: {e}")