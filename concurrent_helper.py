import time
from collections import Counter


def count_words(filename, word):
    with open(filename, "r") as f:
        text = f.read()
    words = text.split()
    word_counts = Counter(words)
    time.sleep(2) # delay of 2 seconds
    return word_counts[word]
























def count_words_cpu_bound(filename, word):
    with open(filename, "r") as f:
        text = f.read()
    words = text.split()
    word_counts = Counter(words)
    # CPU-bound work to simulate heavy computation
    total = 0
    for i in range(90_000_000):
        total += i
    return word_counts[word]
