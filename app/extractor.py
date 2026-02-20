import json
from langchain_core.prompts import ChatPromptTemplate
from app.llm import llm
from app.prompts import EXTRACTION_PROMPT

template = ChatPromptTemplate.from_messages([
    ("system", EXTRACTION_PROMPT),
    ("user", "{input}")
])

def extract_fields(text):
    chain = template | llm
    result = chain.invoke({"input": text})
    try:
        return json.loads(result.content)
    except:
        return {}