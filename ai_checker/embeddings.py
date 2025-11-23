import os
from dotenv import load_dotenv
from langchain.embeddings import OpenAIEmbeddings

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")

def get_embeddings(texts):
    """
    Generate embeddings for a list of texts using OpenRouter embeddings.
    """
    embeddings_model = OpenAIEmbeddings(openai_api_key=API_KEY)
    return embeddings_model.embed_documents(texts)
