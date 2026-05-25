from nltk.stem import PorterStemmer
ps = PorterStemmer()
words = ["running", "played", "happiness", "studies"]
for word in words:
    print(word, "->", ps.stem(word))
