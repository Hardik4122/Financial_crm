from langchain_openai import ChatOpenAI
from .config import PORTKEY_API_KEY, PORTKEY_BASE_URL , PORTKEY_MODEL , PORTKEY_EMBEDDING_MODEL

llm = ChatOpenAI(
    model=PORTKEY_MODEL, 
    base_url=PORTKEY_BASE_URL,
    api_key=PORTKEY_API_KEY,
    default_headers={
        "x-portkey-api-key": PORTKEY_API_KEY,
    },
)