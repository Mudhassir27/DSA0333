# Lesk Algorithm
from nltk.wsd import lesk
from nltk.tokenize import word_tokenize
sentence = input("Enter sentence: ")
word = input("Enter ambiguous word: ")
sense = lesk(word_tokenize(sentence), word)
print("\nSense:", sense)
print("Definition:", sense.definition())
