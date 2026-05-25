# FOPC Parser
expression = input("Enter logical expression: ")
if "(" in expression and ")" in expression:
    print("Valid FOPC Expression")
else:
    print("Invalid Expression")
