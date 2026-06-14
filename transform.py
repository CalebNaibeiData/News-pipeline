import pandas as pd
from extract import extract_articles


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
