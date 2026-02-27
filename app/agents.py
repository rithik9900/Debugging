
from crewai import Agent
from langchain_openai import ChatOpenAI

def create_agents():
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    analyst = Agent(
        role="Financial Analyst",
        goal="Extract structured financial insights from documents",
        backstory="Expert in financial statement analysis.",
        llm=llm,
        verbose=True
    )

    return [analyst]
