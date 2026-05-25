import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger_eng')
text = "The cat is sitting on the mat"
words = nltk.word_tokenize(text)
pos_tags = nltk.pos_tag(words)
print("POS Tags:")
print(pos_tags)
