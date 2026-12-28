import os

from dotenv import load_dotenv
from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate

load_dotenv()


def main():
    print("Hello, World from AI Agents and Harness Foundations!")
    information = """Mark Elliot Zuckerberg (/ˈzʌkərbɜːrɡ/; born May 14, 1984) is an American businessman, webmaster, and programmer who co-founded the social media service Facebook and its parent company Meta Platforms. He is its chairman, chief executive officer (CEO), and controlling shareholder.

Zuckerberg briefly attended Harvard College, and launched Facebook there in February 2004 with his roommates Eduardo Saverin, Andrew McCollum, Dustin Moskovitz and Chris Hughes. Zuckerberg took the company public in May 2012 with majority shares. He became the world's youngest self-made billionaire[a][b] in 2008 at age 23 and has consistently ranked among the world's wealthiest people. According to Forbes, Zuckerberg's estimated net worth stood at US$258 billion as of September 2026.[3]

He has used his funds to organize multiple large donations, including the establishment of the Chan Zuckerberg Initiative. A film based on Zuckerberg's early career, legal troubles and initial success with Facebook, The Social Network, was released in 2010. His prominence and fast rise in the technology industry has prompted political and legal attention. He has been the subject of multiple lawsuits regarding the creation and ownership of the website as well as issues such as user privacy.
"""
    summary_template = """Given the information:
{information} about a person. Please provide the following:
1. A brief summary of the person's background and achievements.
2. One Interesting fact about the person."""

    prompt = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    llm = ChatOpenRouter(
        openrouter_api_key=os.environ.get("OPENROUTER_API_KEY"),
        model=os.environ.get("OPENROUTER_MODEL"),
    )
    # One way to invoke the LLM
    # response = llm.invoke(prompt.format(information=information))
    # print(response)

    chain = prompt | llm
    response= chain.invoke(input={"information": information})
    print(response.content)

if __name__ == "__main__":
    main()
