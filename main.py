import os

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import PromptTemplate
from langchain_openrouter import ChatOpenRouter
from tavily import TavilyClient

load_dotenv()

tavily_client = TavilyClient()


@tool
def search(query: str) -> str:
    """
    Tool that searches the internet
    Args:
        query (str): The search query

    Returns:
        str: The search results
    """
    print(f"Searching for: {query}")
    return tavily_client.search(query=query)


def main():
    print("Hello, World from AI Agents and Harness Foundations!")

    llm = ChatOpenRouter(
        openrouter_api_key=os.environ.get("OPENROUTER_API_KEY"),
        model=os.environ.get("OPENROUTER_MODEL"),
    )
    tools = [search]
    agent = create_agent(model=llm, tools=tools)

    result = agent.invoke(
        {"messages": [HumanMessage(content="Find 3 job positions in London with langchain as a required" \
        "skill and return the job title, company name, and location in a JSON format.")]}
    )
    print(result)

    # One way to invoke the LLM
    # response = llm.invoke(prompt.format(information=information))
    # print(response)


if __name__ == "__main__":
    main()
