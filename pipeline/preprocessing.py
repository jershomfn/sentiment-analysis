from pyspark.ml.feature import Tokenizer, StopWordsRemover

def preprocess(df):
    tokenizer = Tokenizer(inputCol="review_text", outputCol="tokens")
    remover = StopWordsRemover(inputCol="tokens", outputCol="clean_tokens")

    df = tokenizer.transform(df)
    df = remover.transform(df)

    return df