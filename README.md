# LLMOps Learning

AI 应用开发学习项目，基于 **Python + FastAPI + LangChain**，涵盖 Prompt 工程、RAG、Agent、MCP 等核心主题。

## 快速开始

```bash
# 1. 创建虚拟环境
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# 2. 安装依赖
pip install -e ".[dev]"

# 3. 配置环境变量
copy .env.example .env
# 编辑 .env，填入 OPENAI_API_KEY

# 4. 启动开发服务器
python scripts/run_dev.py
# 访问 http://localhost:8000/docs 查看 API 文档
```

## 目录结构

```
llmops_cursor/
├── app/                        # FastAPI Web 应用层
│   ├── main.py                 #   应用入口，创建 FastAPI 实例
│   ├── config/                 #   配置管理（从 .env 加载）
│   │   └── settings.py
│   ├── api/                    #   API 路由
│   │   ├── deps.py             #     依赖注入（LLM、向量库等共享资源）
│   │   └── v1/
│   │       ├── router.py       #     路由聚合
│   │       └── endpoints/      #     各功能端点
│   │           ├── chat.py     #       基础对话
│   │           ├── prompt.py   #       Prompt 渲染
│   │           ├── rag.py      #       RAG 问答
│   │           ├── agent.py    #       Agent 执行
│   │           └── mcp.py      #       MCP 工具调用
│   ├── models/                 #   Pydantic 请求/响应模型
│   │   └── schemas.py
│   └── core/                   #   异常、日志等核心工具
│       └── exceptions.py
│
├── llm/                        # LLM 核心模块
│   ├── prompts/                #   Prompt 工程
│   │   ├── templates/          #     .txt 模板文件
│   │   └── builders.py         #     模板加载与构建
│   ├── chains/                 #   Chain 编排（LCEL 链）
│   │   └── basic.py
│   ├── llms/                   #   LLM 模型工厂
│   │   └── factory.py
│   └── embeddings/             #   Embedding 模型
│       └── factory.py
│
├── rag/                        # RAG 检索增强生成
│   ├── loaders/                #   文档加载（PDF、Markdown、网页…）
│   ├── splitters/              #   文本切分（Chunk）
│   ├── vectorstores/           #   向量数据库（Chroma）
│   ├── retrievers/             #   检索器
│   └── pipelines/              #   完整 RAG 流水线
│
├── agents/                     # Agent 智能体
│   ├── tools/                  #   Agent 可用工具（计算、搜索…）
│   ├── executors/              #   Agent 执行器（ReAct、Tool Calling）
│   └── graphs/                 #   LangGraph 多节点工作流
│
├── mcp/                        # MCP (Model Context Protocol)
│   ├── servers/                #   暴露本项目能力为 MCP Server
│   ├── clients/                #   连接第三方 MCP Server
│   └── tools/                  #   MCP Tool → LangChain Tool 适配
│
├── data/                       # 数据目录
│   ├── raw/                    #   原始文档（PDF、MD、TXT）
│   ├── processed/              #   预处理后的文档
│   └── vectorstore/            #   向量库持久化存储
│
├── notebooks/                  # Jupyter 学习 Notebook
├── scripts/                    # 实用脚本
│   ├── run_dev.py              #   启动开发服务器
│   └── ingest_docs.py          #   文档入库脚本
├── tests/                      # 测试
│   ├── unit/                   #   单元测试
│   └── integration/            #   集成测试
│
├── pyproject.toml              # 项目配置与依赖
├── .env.example                # 环境变量模板
└── .gitignore
```

## 学习路线

| 阶段 | 主题 | 对应目录 | 学习要点 |
|------|------|----------|----------|
| 1 | **Prompt 工程** | `llm/prompts/`, `llm/chains/` | 模板设计、Few-shot、Chain of Thought |
| 2 | **RAG** | `rag/` | 文档加载、切分、Embedding、检索、生成 |
| 3 | **Agent** | `agents/` | Tool 定义、ReAct、LangGraph 工作流 |
| 4 | **MCP** | `mcp/` | MCP 协议、Server/Client、工具适配 |

## 常用命令

```bash
# 文档入库（将 data/raw/ 下的文档向量化）
python scripts/ingest_docs.py

# 运行测试
pytest

# 代码检查
ruff check .
```
