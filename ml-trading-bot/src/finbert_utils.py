from transformers import AutoTokenizer, AutoModelForSequenceClassification
try:
    import torch
except Exception as e:
    raise ImportError(
        "PyTorch (torch) is required but not installed or could not be imported. "
        "Install it with 'pip install torch' or follow instructions at https://pytorch.org/."
    ) from e
from typing import Tuple 
device = "cuda:0" if torch.cuda.is_available() else "cpu"

tokenizer = AutoTokenizer.from_pretrained("ProsusAI/finbert")
model = AutoModelForSequenceClassification.from_pretrained("ProsusAI/finbert").to(device)
labels = ["positive", "negative", "neutral"]

def estimate_sentiment(news):
    if not news:
        return 0.0, labels[-1]

    # normalize input to list of strings
    if isinstance(news, str):
        news = [news]

    # tokenize and move tensors to device correctly
    tokens = tokenizer(news, return_tensors="pt", padding=True, truncation=True)
    tokens = {k: v.to(device) for k, v in tokens.items()}

    # forward pass
    outputs = model(**tokens)
    logits = outputs.logits  # shape: (batch_size, num_labels)

    # aggregate across headlines (sum logits) then softmax
    agg = torch.sum(logits, dim=0)  # shape: (num_labels,)
    probs = torch.nn.functional.softmax(agg, dim=-1)

    top_idx = int(torch.argmax(probs).item())
    probability = float(probs[top_idx].item())
    sentiment = labels[top_idx]
    return probability, sentiment

if __name__ == "__main__":
    tensor, sentiment = estimate_sentiment(['markets responded negatively to the news!','traders were displeased!'])
    print(tensor, sentiment)
    print(torch.cuda.is_available())