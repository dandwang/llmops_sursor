"""RAG 相关 API — 文档上传、检索、问答。"""

from fastapi import APIRouter, UploadFile

from app.models.schemas import RAGQueryRequest, RAGQueryResponse

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile):
    # TODO: 调用 rag/loaders/ 加载文档 → rag/splitters/ 切分 → rag/vectorstores/ 入库
    return {"filename": file.filename, "status": "pending", "message": "待实现文档入库流程"}


@router.post("/query", response_model=RAGQueryResponse)
async def rag_query(request: RAGQueryRequest):
    # TODO: 调用 rag/pipelines/ 执行检索增强生成
    return RAGQueryResponse(
        answer="待实现 RAG 检索问答",
        sources=[],
    )
