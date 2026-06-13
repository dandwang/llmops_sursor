"""文档加载工具 — 封装 LangChain Document Loader。"""

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_pdf(file_path: str | Path):
    """加载 PDF 文件，返回 Document 列表。"""
    loader = PyPDFLoader(str(file_path))
    return loader.load()


def load_text(file_path: str | Path):
    """加载纯文本 / Markdown 文件。"""
    loader = TextLoader(str(file_path), encoding="utf-8")
    return loader.load()
