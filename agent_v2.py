from langchain_openai import ChatOpenAI
from langchain.agents import initialize_agent, AgentType
from langchain.tools import Tool

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def dummy_tool(input_text: str) -> str:
    return f"虚拟工具收到：{input_text}"

tools = [
    Tool(
        name="Dummy Tool",
        func=dummy_tool,
        description="直接返回输入的测试工具"
    )
]

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

result = agent.invoke({"input": "中国最高的山是哪座？"})
print(result["output"])
