from typing import TypedDict, Literal
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
import os

load_dotenv()

#1. 初始化大模型
llm = ChatOpenAI(
    model=os.getenv("MODEL"),
    api_key=os.getenv("API_KEY"),
    base_url=os.getenv("BASE_URL")
)

#2. 定义整个工作流共享的状态
class AgentState(TypedDict):
    question: str
    category: str
    answer: str

#3. 定义节点: 问题分类
def classify(state: AgentState):
    question = state["question"]
    response = llm.invoke(
        # python语法: 格式化字符串
        f"""
        判断用户问题属于哪一类，只回答一个词：
        technical（技术问题）
        general（普通问题）

        用户问题：{question}
        """
    )

    # response.content
    # llm.invoke(...) 返回的是一个 AIMessage 对象，文本内容在它的 .content 属性里（比如 " Technical\n"）。

    # .strip()
    # 去掉首尾的空白字符（空格、换行 \n、制表符等）。大模型经常在答案前后带换行或空格，如果不处理，后面 state["category"] == "technical" 之类的判断就会失败。

    # .lower()
    # 全部转成小写。模型可能回答 Technical、TECHNICAL、technical，统一小写后才能保证后续路由/判断的结果一致。
    category = response.content.strip().lower()

    # 判断子串是否出现"technical"
    if "technical" in category:
        category = "technical"
    else:
        category = "general"

    return {"category": category}

#4. 定义技术问题处理节点
def handle_technical(state: AgentState):
    response = llm.invoke(
        f"请作为技术专家回答: {state['question']}"
    )

    return {"answer": response.content}

#5. 定义普通问题处理节点
def handle_general(state: AgentState):
    response = llm.invoke(
        f"请简洁回答: {state['question']}"
    )

    return {"answer": response.content}

#6. 定义条件路由
#Literal用于限制一个变量只能取指定的几个具体值
def route(state: AgentState) -> Literal["technical", "general"]:
    if state["category"] == "technical":
        return "technical"
    return "general"

#7. 构件图
builder = StateGraph(AgentState)
builder.add_node("classify", classify)
builder.add_node("technical", handle_technical)
builder.add_node("general", handle_general)

builder.add_edge(START, "classify")

builder.add_conditional_edges(
    "classify",
    route,
    {
        "technical": "technical",
        "general": "general",
    }
)

builder.add_edge("technical", END)
builder.add_edge("general", END)

#8. 编译工作流
graph = builder.compile()

#9. 执行
result = graph.invoke({
    "question": "Python 中如何使用 asyncio 实现异步网络通信？",
    "category": "",
    "answer": "",
})

print(result["answer"])