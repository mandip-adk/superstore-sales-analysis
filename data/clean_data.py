## Remove duplicates, handel missing, fix dates

import pandas as pd



def clean_data():
    df = pd.read_csv("data/train.csv")

    df = df.drop_duplicates()
    df = df.fillna({"Postal Code" : 0})
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df
