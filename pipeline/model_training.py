from pyspark.ml.feature import HashingTF, IDF, StringIndexer
from pyspark.ml.classification import LogisticRegression
from pyspark.ml import Pipeline

def train_model(df):
    tf = HashingTF(inputCol="clean_tokens", outputCol="rawFeatures")
    idf = IDF(inputCol="rawFeatures", outputCol="features")
    label_indexer = StringIndexer(inputCol="sentiment", outputCol="label")

    lr = LogisticRegression(maxIter=20)

    pipeline = Pipeline(stages=[tf, idf, label_indexer, lr])
    model = pipeline.fit(df)

    return model