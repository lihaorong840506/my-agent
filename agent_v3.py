from langchain.tools import Tool
from langchain.agents import initialize_agent, AgentType
from langchain_openai import ChatOpenAI
import requests

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def search(query: str) -> str:
    res = requests.get(f"https://api.duckduckgo.com/?q={query}&format=json")
    data = res.json()
    return data.get("AbstractText", "没找到结果")

search_tool = Tool(
    name="DuckDuckGo Search",
    func=search,
    description="用来搜索互联网信息"
)

agent = initialize_agent(
    tools=[search_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

agent.run("查一下北京今天的天气")
