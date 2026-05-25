# Agreement Checker
sentence = input("Enter sentence: ").split()
subject = sentence[0]
verb = sentence[1]
if subject in ["He", "She", "John"] and verb.endswith("s"):
    print("Sentence has correct agreement")
elif subject in ["I", "We", "They"] and not verb.endswith("s"):
    print("Sentence has correct agreement")
else:
    print("Agreement Error")
