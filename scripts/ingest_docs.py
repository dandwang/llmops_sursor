"""将 data/raw/ 下的文档导入向量库。"""

from pathlib import Path

from rag.loaders.document import load_text
from rag.splitters.text_splitter import get_text_splitter
from rag.vectorstores.chroma_store import get_vectorstore

RAW_DIR = Path(__file__).parent.parent / "data" / "raw"


def ingest_documents():
    splitter = get_text_splitter()
    vectorstore = get_vectorstore()

    for file_path in RAW_DIR.glob("*"):
        if file_path.suffix in (".md", ".txt"):
            print(f"Processing: {file_path.name}")
            docs = load_text(file_path)
            chunks = splitter.split_documents(docs)
            vectorstore.add_documents(chunks)
            print(f"  → {len(chunks)} chunks added")

    print("Done!")


if __name__ == "__main__":
    ingest_documents()
