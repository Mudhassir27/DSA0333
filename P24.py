# Dialog Act Recognition
sentence = input("Enter dialog: ")
if sentence.endswith("?"):
    print("Dialog Act: Question")
elif "thank" in sentence.lower():
    print("Dialog Act: Thanking")
else:
    print("Dialog Act: Statement")
