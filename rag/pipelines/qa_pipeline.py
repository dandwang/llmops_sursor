"""RAG 问答 Pipeline — 检索 + 生成的完整链路。"""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from langchain_core.prompts import PromptTemplate

from llm.llms.factory import get_chat_model
from llm.prompts.builders import load_prompt_template
from rag.retrievers.factory import get_retriever


def format_docs(docs) -> str:
    return "\n\n".join(doc.page_content for doc in docs)


def create_rag_chain(top_k: int = 4):
    """构建 RAG Chain: Retriever → Prompt → LLM → Output。"""
    retriever = get_retriever(top_k=top_k)
    prompt_template: PromptTemplate = load_prompt_template("rag_qa")
    llm = get_chat_model()

    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt_template
        | llm
        | StrOutputParser()
    )
    return chain
