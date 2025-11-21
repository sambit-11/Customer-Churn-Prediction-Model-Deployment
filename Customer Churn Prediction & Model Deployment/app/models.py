from sklearn.preprocessing import LabelEncoder

def preprocess(df):
    df = df.dropna()
    cat_cols = df.select_dtypes("object").columns

    enc = LabelEncoder()
    for c in cat_cols:
        df[c] = enc.fit_transform(df[c])

    return df
