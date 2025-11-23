"""
ai_checker package initialization.

This package contains modules for:
- Embeddings generation
- Document retrieval
- Claim verification
- Prompt templates
"""

from .embeddings import get_embeddings
from .retriever import init_vectorstore, add_documents, retrieve_relevant_docs
from .verifier import verify_claim
from .prompts import CLAIM_CHECK_PROMPT
