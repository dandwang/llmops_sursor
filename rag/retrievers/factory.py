"""检索器工厂。"""

from langchain_core.vectorstores import VectorStoreRetriever

from rag.vectorstores.chroma_store import get_vectorstore


def get_retriever(top_k: int = 4) -> VectorStoreRetriever:
    vectorstore = get_vectorstore()
    return vectorstore.as_retriever(search_kwargs={"k": top_k})
