from dotenv import load_dotenv
import os

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama

from third_parties import linkedin
from agents.linkedin_lookup_agent import lookup as linkedin_lookup_agent

# information = """
# Michael Daniel Higgins (Irish: Mícheál Dónal Ó hUigínn; born 18 April 1941) is an Irish politician, poet, broadcaster, and sociologist who has been serving as the president of Ireland since 2011.[2] Entering national politics through the Labour Party, he served as a senator from 1973 to 1977 having been nominated by the Taoiseach.[3] Elected in 1981 as a Teachta Dála (TD), he represented the Galway West constituency from 1981 to 1982 and 1987 to 2011.[3]

# Between these terms, he returned to Seanad Éireann from 1983 to 1987 as a senator for the National University.[3] He served as minister for arts, culture and the Gaeltacht from 1993 to 1997 and mayor of Galway from 1981 to 1982 and 1990 to 1991. Higgins was the president of the Labour Party from 2003 to 2011, until he resigned following his election as president of Ireland.[4][5]

# Higgins has used his time in office as president to address issues concerning justice, social equality, social inclusion, anti-sectarianism, anti-racism, and reconciliation. He made the first state visit by an Irish president to the United Kingdom in April 2014.

# Higgins ran for a second term as president of Ireland in 2018 and was re-elected in a landslide victory. Higgins attained the largest personal mandate in the history of the Republic of Ireland, with 822,566 first-preference votes. Higgins's second presidential inauguration took place on 11 November 2018.
# """

def ice_breaker_with(name: str) -> str:
    linkedin_username = linkedin_lookup_agent(name)
    linkedin_data = linkedin.scrape_linkedin_profile(url=linkedin_username)

    summary_template = """
        Given the Linkedin information {information} about a person from I want you to create:
        1. A short summary of the person.
        2 Two interesting facts about the person.
    """

    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template,
    )

    # Cheapest model available, can switch to using better ones if needed
    chat_model = ChatOpenAI(
        temperature=0,
        model="gpt-4o-mini",
        api_key=os.getenv("OPEN_AI_SECRET_KEY")
    )

    # Can switch models to run locally also
    # chat_model = ChatOllama(model="llamba3")

    chain = summary_prompt_template | chat_model | StrOutputParser()

    res = chain.invoke(input={"information": linkedin_data})
    print(res)

if __name__ == "__main__":
    # Load environment variables from .env file
    load_dotenv()

    print("Ice Breaker Enter")
    ice_breaker_with("Eoin Molloy")

# pprint.pprint(requests.get("https://gist.githubusercontent.com/molloe/fe5f33f6ef878d70367ed92f14d3fd52/raw/a4b9aa98b61507517d321ebb0a8966ae9d44d4b4/eoin-molloy-linkedin.json").json())