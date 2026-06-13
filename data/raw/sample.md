"""示例文档 — 用于 RAG 学习测试。"""

# LangChain 简介

LangChain 是一个用于开发 LLM 应用的框架，提供了以下核心能力：

1. **Prompt 模板**：结构化管理和渲染 Prompt
2. **Chain 编排**：将多个组件串联成处理流水线
3. **RAG**：检索增强生成，让 LLM 基于私有知识回答
4. **Agent**：让 LLM 自主决策并调用工具完成任务

## 核心概念

- **Document**：文档对象，包含 page_content 和 metadata
- **Embedding**：将文本转换为向量表示
- **VectorStore**：存储和检索向量化的文档
- **Retriever**：从 VectorStore 中检索相关文档
