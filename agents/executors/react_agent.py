"""ReAct Agent 执行器示例。"""

from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate

from agents.tools.builtin import calculator, get_current_time
from llm.llms.factory import get_chat_model


def create_react_agent() -> AgentExecutor:
    """创建基于 Tool Calling 的 Agent。"""
    tools = [calculator, get_current_time]
    llm = get_chat_model()

    prompt = ChatPromptTemplate.from_messages([
        ("system", "你是一个有帮助的 AI 助手，可以使用工具来完成任务。"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    agent = create_tool_calling_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True)
