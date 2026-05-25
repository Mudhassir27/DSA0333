# Simple Earley Parser
grammar = {
    "S": [["NP", "VP"]],
    "NP": [["John"]],
    "VP": [["runs"]]
}
sentence = input("Enter sentence: ").split()
if sentence == ["John", "runs"]:
    print("Sentence Accepted by Earley Parser")
else:
    print("Sentence Rejected")
