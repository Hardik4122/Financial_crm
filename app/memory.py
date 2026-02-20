from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI , OpenAIEmbeddings
from .config import PORTKEY_API_KEY, PORTKEY_BASE_URL , PORTKEY_MODEL , PORTKEY_EMBEDDING_MODEL

embeddings = OpenAIEmbeddings(
    model=PORTKEY_EMBEDDING_MODEL,
    base_url=PORTKEY_BASE_URL,
    api_key=PORTKEY_API_KEY,
    default_headers={
        "x-portkey-api-key": PORTKEY_API_KEY,
    },
)

vector_db = FAISS.from_texts(
    ["initial memory"],
    embedding=embeddings
)

def store_message(text):
    vector_db.add_texts([text])
    
def recall(query):
    docs = vector_db.similarity_search(query, k=1)
    return " ".join([doc.page_content for doc in docs])