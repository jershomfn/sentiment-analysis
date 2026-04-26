from pipeline.data_ingestion import load_data
from pipeline.preprocessing import preprocess
from pipeline.model_training import train_model


def run_pipeline():
    print("Loading data...")
    df = load_data("reviews.csv")

    print("Preprocessing data...")
    df_clean = preprocess(df)

    print("Training model...")
    model = train_model(df_clean)
    predictions = model.transform(df_clean)

    predictions.select("review_text", "prediction").show(10)

    summary = predictions.groupBy("prediction").count()
    summary.show()

    print("Pipeline executed successfully")

if __name__ == "__main__":
    run_pipeline()