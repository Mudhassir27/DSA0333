import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
text = "The cats are playing in the garden"
tokens = nltk.word_tokenize(text)
pos_tags = nltk.pos_tag(tokens)
print("Tokens:", tokens)
print("POS Tags:", pos_tags)
