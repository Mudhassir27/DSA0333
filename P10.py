# Transformation-Based POS Tagging
sentence = input("Enter sentence: ").split()
tags = []
# Initial tagging
for word in sentence:
    if word.endswith("ing"):
        tags.append((word, "VERB"))
    else:
        tags.append((word, "NOUN"))
# Transformation Rule
# If previous word is "to", next word becomes VERB
for i in range(1, len(tags)):
    if tags[i-1][0] == "to":
        tags[i] = (tags[i][0], "VERB")
print("\nTagged Sentence:\n")
for word, tag in tags:
    print(word, "->", tag)
