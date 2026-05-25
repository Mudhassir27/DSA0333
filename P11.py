# Top-Down Parser
grammar = {
    "S": [["NP", "VP"]],
    "NP": [["John"], ["Mary"]],
    "VP": [["runs"], ["eats"]]
}
sentence = input("Enter sentence: ").split()
def parse(symbol, words):
    if len(words) == 0:
        return False
    if symbol not in grammar:
        return words[0] == symbol and len(words) == 1
    for rule in grammar[symbol]:
        if len(rule) == len(words):
            success = True
            for r, w in zip(rule, words):
                if r in grammar:
                    if not parse(r, [w]):
                        success = False
                elif r != w:
                    success = False
            if success:
                return True
    return False
if parse("S", sentence):
    print("Sentence Accepted")
else:
    print("Sentence Rejected")
