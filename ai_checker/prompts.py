CLAIM_CHECK_PROMPT = """
You are a logic and truth verification engine.
You are given a user claim and relevant documents.

1. Analyze the claim for logical validity.
2. Check factual accuracy against the documents.
3. Give verdict: TRUE / LIKELY TRUE / MIXED / LIKELY FALSE / FALSE
4. Give confidence score (0-100)
5. Provide reasoning (3-6 sentences)
6. Provide evidence from documents (doc id + quote)
7. Suggest corrected claim if necessary

Claim: {claim}
Documents: {docs}

Respond in JSON:
{{
  "verdict": "",
  "confidence": 0,
  "reasoning": "",
  "evidence": [],
  "corrected_claim": ""
}}
"""
