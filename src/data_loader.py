import pandas as pd

def load_jobs(path="../data/job_recommendation_dataset.csv"):
    df = pd.read_csv(path)
    return df
