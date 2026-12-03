"Ejercicio de FreeCodeCamp"

"19/11/2026"

def one_hundred(chars):
    chars_copy = chars
    while len(chars_copy) <= 100:
        chars_copy += chars

    if len(chars_copy) != 100:
        lon = len(chars_copy) - 100
        chars = chars_copy[0:len(chars_copy)-lon]
        return chars
    
    return chars_copy
one_hundred("One hundred ")

