import os
import requests
import pprint
from dotenv import load_dotenv

load_dotenv()

def scrape_linkedin_profile(url: str, mock: bool = True) -> dict:
    """
    Scrape a LinkedIn profile from a given URL.
    If mock is True, return a mock response instead of scraping.
    """
    if mock:
        response = requests.get(os.getenv("LINKEDIN_GIST_URL"), timeout=10)
    else:
        # Use Scraping.io, only have a certain amount of tokens so dont do it all the time
        api_endpoint = os.getenv("SCRAPING_IO_API_URL")
        params = {
            "apiKey": os.getenv("SCRAPING_IO_API_KEY"),
            "linkedInUrl": url
        }
        headers = {
            "x-api-key": os.getenv("SCRAPING_IO_API_KEY")
        }
        response = requests.get(api_endpoint, params=params, headers=headers, timeout=10)

    data = response.json().get('person')

    # remove empty / redundant fields
    # Get charged per input token and active context so important to save money by not sending it useless info
    data = {
        k: v
        for k, v in data.items()
        if v not in [None, "", "", []] and k not in ['certifications']
    }

    print("Scraped and cleaned profile data")
    return data

if __name__ == "__main__":
    profile_data = scrape_linkedin_profile("https://www.linkedin.com/in/eoin-molloy/", mock=True)
    pprint.pprint(profile_data)