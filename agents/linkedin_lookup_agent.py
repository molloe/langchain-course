import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from dotenv import load_dotenv

load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from langchain.agents import (
    create_react_agent,
    AgentExecutor
)
from langchain import hub
from tools.tools import get_profile_url_tavily

# Create a LANGSMITH_API_KEY in Settings > API Keys
# from langsmith import Client
# client = Client(api_key=LANGSMITH_API_KEY)
# prompt = client.pull_prompt("hwchase17/react", include_model=True)

def lookup(name: str) -> str:
    """
    
    """

    # With more tools and more complex tasks we will need more powerful models, gpt-4 turbo, gpt-5. claude sonnet etc
    llm = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini",
        api_key=os.getenv("OPEN_AI_SECRET_KEY")
    )

    template = """
        given the full name of {name_of_person} I want you to get me a link to their Linkedin profile page.
        Your answer should contain only a URL
    """

    prompt_template = PromptTemplate(template=template, input_variables=["name_of_person"])

    tools_for_agent = [
        Tool(
            name="Crawl Google for linkedin profile pages",
            func=get_profile_url_tavily,
            description="Useful for when you need to get the Linkedin Page Url"
        )
    ]
    
    # https://smith.langchain.com/hub/hwchase17/react
    # Prompt for a react agent, from the creator of langchain
    react_prompt = hub.pull('hwchase17/react')
    agent = create_react_agent(llm=llm, tools=tools_for_agent, prompt=react_prompt)
    agent_executor= AgentExecutor(agent=agent, tools=tools_for_agent, verbose=True)

    res = agent_executor.invoke(input={
        "input": prompt_template.format_prompt(name_of_person=name)
    })

    linkedin_url = res['output']    
    return linkedin_url

if __name__ == "__main__":
    linkedin_url = lookup("Rebecca Leeser")
    print(linkedin_url)