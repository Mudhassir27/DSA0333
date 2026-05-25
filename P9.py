# Rule-Based POS Tagging
import re
sentence = input("Enter a sentence: ").split()
for word in sentence:
    if re.match(r'.*ing$', word):
        tag = "VERB"
    elif re.match(r'.*ed$', word):
        tag = "VERB"
    elif re.match(r'.*ly$', word):
        tag = "ADVERB"
    elif re.match(r'.*ness$', word):
        tag = "NOUN"
    else:
        tag = "NOUN"
    print(word, "->", tag)
