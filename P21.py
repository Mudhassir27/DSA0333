# Noun Phrase Extraction
import spacy
nlp = spacy.load("en_core_web_sm")
text = input("Enter sentence: ")
doc = nlp(text)
print("\nNoun Phrases:\n")
for chunk in doc.noun_chunks:
    print(chunk.text)
