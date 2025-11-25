import asyncio
import logging
from fastapi_mail import FastMail, MessageSchema, MessageType
from configs.email_config import email_conf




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


async def prepare_mail():
	"""
	Sends a GET request to the template service, along with a payload
	that the template uses to subtitute for the placeholders.
	"""
	

async def send_mail():
	"""Async function serves the purpose of sending an Email."""
	message = MessageSchema(
		subject="",
		recipients="",
		body="",
		subtype=MessageType.html
		)
	fm = FastMail(email_conf)
	await fm.send_message(message)


if __name__ == "__main__":
	try:
		asyncio.run()
	except KeyboardInterrupt:
		logger.info("Email Worker stopped manually.")
	except Exception as e:
		logger.error(f"Fatal error during execution: {e}")