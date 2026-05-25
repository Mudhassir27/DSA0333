# English to French Translation
from transformers import pipeline
translator = pipeline("translation_en_to_fr")
text = input("Enter English text: ")
translation = translator(text)
print("\nFrench Translation:\n")
print(translation[0]['translation_text'])
