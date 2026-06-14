import requests
from dotenv import load_dotenv
import os


load_dotenv()


def extract_articles():
    url = os.getenv('URL')
    response = requests.get(url)
    # print(response.status_code)
    data = response.json()
    #data
    articles = data['articles']
    return articles