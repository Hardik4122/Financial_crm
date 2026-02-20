import os 
from dotenv import load_dotenv

load_dotenv()

PORTKEY_API_KEY = os.getenv("PORTKEY_API_KEY")
PORTKEY_BASE_URL = os.getenv("PORTKEY_BASE_URL")
PORTKEY_MODEL = os.getenv("PORTKEY_MODEL")
PORTKEY_EMBEDDING_MODEL = os.getenv("PORTKEY_EMBEDDING_MODEL")
