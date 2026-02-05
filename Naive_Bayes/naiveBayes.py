import os
import csv
import math
import json
from collections import defaultdict, Counter

# Function to read and preprocess data
def load_data(filename):
    data = []
    with open(filename, encoding="utf-8") as f:
        reader = csv.reader(f)
        for topic, text in reader:
            words = [w.lower() for w in text.split() if len(w) > 3]  # Remove short words and lowercase the rest
            data.append((topic, words))
    return data

# Ensure the script is in the correct directory
script_dir = os.path.dirname(os.path.abspath(__file__))  # Get the folder where the script is located
train_file = os.path.join(script_dir, "bbc_train.csv")
test_file = os.path.join(script_dir, "bbc_test.csv")

# Load and preprocess data
train_data = load_data(train_file)
test_data = load_data(test_file)

# Calculate prior probabilities P(c) and word counts for each topic
topic_counts = Counter([topic for topic, _ in train_data])
total_articles = sum(topic_counts.values())  # Total number of articles
topic_probs = {c: count / total_articles for c, count in topic_counts.items()}

word_counts = defaultdict(lambda: defaultdict(int))
topic_word_totals = defaultdict(int)
vocabulary = set()

# Count word occurrences for each topic
for topic, words in train_data:
    for word in words:
        word_counts[topic][word] += 1
        topic_word_totals[topic] += 1
        vocabulary.add(word)

# Vocabulary size
vocab_size = len(vocabulary)

# Function to calculate P(w|c) with Laplace smoothing
def word_prob(word, topic):
    return (word_counts[topic][word] + 1) / (topic_word_totals[topic] + vocab_size)

# Function to classify a new article
def classify_article(words):
    topic_scores = {}
    for topic in topic_probs:
        log_prob = math.log(topic_probs[topic])  # Start with the log of P(c)
        for word in words:
            log_prob += math.log(word_prob(word, topic) if word in vocabulary else 1 / (topic_word_totals[topic] + vocab_size))
        topic_scores[topic] = log_prob
    return max(topic_scores, key=topic_scores.get)

# Evaluate accuracy on test data
correct = 0
total_articles = len(test_data)  # Total number of test articles

for actual_topic, words in test_data:
    predicted_topic = classify_article(words)
    if predicted_topic == actual_topic:
        correct += 1

accuracy = correct / total_articles * 100
print(f"Accuracy: {accuracy:.2f}%")
print(f"We correctly guessed {correct} out of {total_articles} articles.")

# Optionally, save model data for reuse
model_data = {
    "topic_probs": topic_probs,
    "word_counts": {topic: dict(counts) for topic, counts in word_counts.items()},
    "topic_word_totals": topic_word_totals,
    "vocab_size": vocab_size
}

with open(os.path.join(script_dir, "nb_model.json"), "w") as f:
    json.dump(model_data, f)
