# Simple Stochastic POS Tagger
import random
# Training data with probabilities
pos_probabilities = {
    "I": {"PRON": 1.0},
    "eat": {"VERB": 0.8, "NOUN": 0.2},
    "apple": {"NOUN": 0.9, "VERB": 0.1},
    "a": {"DET": 1.0}
}
sentence = input("Enter a sentence: ").split()
print("\nPOS Tagging Result:\n")
for word in sentence:
    if word in pos_probabilities:
        tags = list(pos_probabilities[word].keys())
        probs = list(pos_probabilities[word].values())
        tag = random.choices(tags, probs)[0]
        print(word, "->", tag)
    else:
        print(word, "-> UNKNOWN")
