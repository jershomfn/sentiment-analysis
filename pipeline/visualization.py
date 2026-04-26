import matplotlib.pyplot as plt
import seaborn as sns

def visualize(summary):
    plt.figure(figsize=(6,4))
    sns.barplot(x=summary.index, y=summary.values)
    plt.title("Sentiment Distribution")
    plt.xlabel("Sentiment")
    plt.ylabel("Count")
    plt.show()