import os, json
from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from .prompts import CLAIM_CHECK_PROMPT

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")

def verify_claim(claim, retrieved_docs):
    """
    Verify claim using LLM and retrieved documents
    """
    docs_text = "\n".join([f"{i}: {d.page_content}" for i,d in enumerate(retrieved_docs)])
    prompt = PromptTemplate(
        template=CLAIM_CHECK_PROMPT,
        input_variables=["claim", "docs"]
    )
    llm_input = prompt.format(claim=claim, docs=docs_text)

    llm = ChatOpenAI(openai_api_key=API_KEY, temperature=0)
    response = llm.predict(llm_input)

    # Attempt to parse JSON
    try:
        return json.loads(response)
    except:
        return {"verdict":"ERROR","confidence":0,"reasoning":response,"evidence":[],"corrected_claim":""}
