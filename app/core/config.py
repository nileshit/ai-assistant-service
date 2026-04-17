import os
from dotenv import load_dotenv

load_dotenv()

# Define it at the module level so you can import it directly
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") 

# Optional: keep the class structure if you prefer it for later
class Settings:
    PROJECT_NAME: str = "AI Assistant Service"
    MODEL_NAME: str = "gemini-2.5-flash"

settings = Settings()