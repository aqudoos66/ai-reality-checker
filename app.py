import streamlit as st
from ai_checker.retriever import init_vectorstore, retrieve_relevant_docs
from ai_checker.verifier import verify_claim

st.set_page_config(page_title="AI Reality Checker", layout="centered")
st.title("AI Reality Checker (Logic & Truth Verification Engine)")

claim = st.text_area("Enter your claim here:")

if st.button("Check"):
    if not claim.strip():
        st.warning("Please enter a claim.")
    else:
        st.info("Checking claim, please wait...")
        vectorstore = init_vectorstore()
        retrieved_docs = retrieve_relevant_docs(vectorstore, claim)
        result = verify_claim(claim, retrieved_docs)

        st.subheader("Verdict")
        st.write(result.get("verdict", "N/A"))
        st.subheader("Confidence")
        st.write(f"{result.get('confidence', 0)}%")
        st.subheader("Reasoning")
        st.write(result.get("reasoning", "N/A"))
        st.subheader("Evidence")
        for e in result.get("evidence", []):
            st.write(e)
        if result.get("corrected_claim"):
            st.subheader("Suggested Corrected Claim")
            st.write(result["corrected_claim"])
