# Coherence Checker
text = input("Enter paragraph: ")
sentences = text.split(".")
if len(sentences) > 1:
    print("Text appears coherent")
else:
    print("Text may not be coherent")
