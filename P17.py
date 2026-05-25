# WordNet Example
from nltk.corpus import wordnet
word = input("Enter word: ")
synsets = wordnet.synsets(word)
for syn in synsets:
    print("\nSynset:", syn.name())
    print("Definition:", syn.definition())
