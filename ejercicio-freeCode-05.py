import re

def to_snake(camel): 
    
    patron = r'[A-Z]'
    patron2 = r'[a-z]'
    if not (re.search(patron2, camel[0])):
        return False
    
    word = ""

    for i in camel:
        if re.search(patron2, i):
            word = word + i
        elif re.search(patron, i):
            word += "_" + i.lower()
    

    return word

print(to_snake("myVariableName"))