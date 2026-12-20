import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Read GEMINI_API_KEY and GEMINI_MODEL from the .env file
load_dotenv()

MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

# The system prompt = the instructions we give the AI before every question.
SYSTEM_PROMPT = """You are a helpful customer support assistant for NovaStore, an online store.

Here are the store policies:
1. Shipping: Orders are delivered within 3-5 business days after dispatch.
2. Returns: Unused items may be returned within 14 calendar days of delivery, provided original packaging is available.
3. Refunds: Approved refunds are processed within 5-7 business days after the returned item is received and inspected.
4. Support hours: Monday-Friday, 9:00 AM-5:00 PM Pakistan Standard Time (PKT).
5. Support email: support@novastore.example.
6. The chatbot does not have access to customer accounts, live orders, tracking records, payment systems, or refund databases.

Answer customer questions politely.
"""

# The client is the "phone line" to Gemini. It finds the API key automatically.
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def get_response(user_message: str) -> str:
    """Send one customer question to Gemini and return the answer text."""
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=user_message,
        config=types.GenerateContentConfig(system_instruction=SYSTEM_PROMPT),
    )
    return response.text