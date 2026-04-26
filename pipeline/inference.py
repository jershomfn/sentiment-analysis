from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

model_name = "nlptown/bert-base-multilingual-uncased-sentiment"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

def predict(text):
    tokens = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    out = model(**tokens)
    score = torch.softmax(out.logits, dim=1)
    return torch.argmax(score).item() + 1