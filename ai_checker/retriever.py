from langchain.vectorstores import Chroma
from langchain.docstore.document import Document

def init_vectorstore(persist_directory="vectorstore"):
    """
    Initialize a Chroma vectorstore, create directory if not exists.
    """
    return Chroma(persist_directory=persist_directory, embedding_function=None)

def add_documents(vectorstore, docs):
    """
    Add documents to the vectorstore.
    """
    vectorstore.add_documents([Document(page_content=d, metadata={"source": f"doc_{i}"}) for i,d in enumerate(docs)])
    vectorstore.persist()

def retrieve_relevant_docs(vectorstore, query, k=3):
    """
    Retrieve top-k relevant documents for a query.
    """
    return vectorstore.similarity_search(query, k=k)
