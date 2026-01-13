import pandas as pd

def load_articles(path="../data/articles.csv"):
    return pd.read_csv(path, sep=";")

def load_matches(path="../data/matches.csv"):
    return pd.read_csv(path, sep=";")

def load_fifa_scores(path="../data/fifa_rankings.csv"):
    return pd.read_csv(path)
