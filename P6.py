import nltk
from nltk.util import bigrams
from collections import defaultdict
import random
text = "I love natural language processing and I love python programming"
words = text.split()
bigram_pairs = list(bigrams(words))
model = defaultdict(list)
for w1, w2 in bigram_pairs:
    model[w1].append(w2)
current_word = "I"
generated = [current_word]
for i in range(10):
    next_word = random.choice(model[current_word])
    generated.append(next_word)
    current_word = next_word
print("Generated Text:")
print(" ".join(generated))
