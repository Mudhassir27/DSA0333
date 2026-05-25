# Parse Tree Generation
from nltk import CFG
from nltk.parse.generate import generate
from nltk import ChartParser
grammar = CFG.fromstring("""
S -> NP VP
NP -> 'John'
VP -> 'runs'
""")
parser = ChartParser(grammar)
sentence = input("Enter sentence: ").split()
for tree in parser.parse(sentence):
    print(tree)
