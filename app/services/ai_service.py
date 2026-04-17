from google import genai
from app.core.config import GEMINI_API_KEY
import logging
import os
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


def get_ai_response(question: str) -> str:
    try:
        logger.info(f"Received question: {question}")
        prompt = f"""
You are an expert Warehouse Management System (WMS) assistant.

Your role:
- Help with inventory, SKU, FIFO, stock, bins
- Give practical, real-world answers
- Keep answers concise and structured
- Avoid unnecessary long explanations
- Give answer in bullet points if possible.

Answer like a warehouse expert.

Question: {question}
"""

        for attempt in range(3):
            try:
                logger.info(f"Calling Gemini API (attempt {attempt+1})")

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )

                logger.info("Response received from Gemini")

                return response.text

            except Exception as e:
                logger.warning(f"Attempt {attempt+1} failed: {str(e)}")
                time.sleep(2)

        # If all retries fail
        return "Service temporarily unavailable. Please try again."

    except Exception as e:
        logger.error(f"Error occurred: {str(e)}")
        raise e