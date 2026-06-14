import requests
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy import create_engine, text
import os


load_dotenv()

def extract_articles():
    url = 'https://newsapi.org/v2/everything?q=tesla&from=2026-05-14&sortBy=publishedAt&apiKey=2bb8835c1ed54fdf84fe05c29f655ee2'
    response = requests.get(url)
    # print(response.status_code)
    data = response.json()
    articles=data['articles']
    #data
    return articles


def transform_articles(articles):
    articles_list = articles
    #articles_list

    articles_df=pd.DataFrame(articles_list)
    #articles_df.head()

    #articles_df['content']

    articles_df.drop(columns=['source','urlToImage'], inplace=True)
    #articles_df.head()

    articles_df.rename(columns={'publishedAt': 'published_at'}, inplace=True)
    #articles_df.head()

    return articles_df


def load_articles(articles_df):
   DB_host = os.getenv('DB_HOST')
   DB_database = os.getenv('DB_NAME')
   DB_user = os.getenv('DB_USER')
   DB_password = os.getenv('DB_PASSWORD')
   DB_port = os.getenv('DB_PORT')

   engine = create_engine(
            f'postgresql+psycopg2://{DB_user}:{DB_password}@{DB_host}:{DB_port}/{DB_database}'
            )

   with engine.connect() as conn:
      resort = conn.execute(text('select 1;'))
      for i in resort:
          print(i)

   articles_df.to_sql('articles', engine, if_exists='replace',index=False) 


def main():
    articles = extract_articles()
    articles_df = transform_articles(articles)
    load_articles(articles_df)
    print('ELT process completed successfully')

if __name__ == '__main__':
    main()