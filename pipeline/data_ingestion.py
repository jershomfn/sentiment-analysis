from pyspark.sql import SparkSession

def load_data(path="reviews.csv"):
    spark = SparkSession.builder.appName("SentimentPipeline").getOrCreate()
    df = spark.read.csv(path, header=True, inferSchema=True)
    return df