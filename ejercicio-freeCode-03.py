from re import search

def is_match(fingerprint_a, fingerprint_b):

    if len(fingerprint_a) != len(fingerprint_b):
        return False
    
    patron = r"[a-z]"
    huella1 = fingerprint_a
    huella2 = fingerprint_b
    tuplas_chars = []

    maximo = max(len(huella1), len(huella2))
    j = 0
    cant_diferente = 0

    for i in range(maximo):
        if i > j:
            tuplas_chars.append((huella1[i], " "))
        else:
            tuplas_chars.append((huella1[i], huella2[j]))

        j += 1

        char1, char2 = tuplas_chars[i][0], tuplas_chars[i][1]
                    
        if not (search(patron, char1) and search(patron, char2)):
            return False
        if char1 != char2:
            cant_diferente += 1

    print(tuplas_chars)
    
    if cant_diferente == 0:
            return True
    else:
        porcentaje = (len(huella1) * 10) // 100
        if cant_diferente <= porcentaje:
            return True      
    return False


"SOLUCION IA"

def is_match2(fingerprint_a, fingerprint_b):
    if len(fingerprint_a) != len(fingerprint_b):
        return False

    cant_diferente = 0

    for char1, char2 in zip(fingerprint_a, fingerprint_b):
        print(char1, char2)
        if not ("a" <= char1 <= "z" and "a" <= char2 <= "z"):
            return False
        if char1 != char2:
            cant_diferente += 1

    return cant_diferente * 10 <= len(fingerprint_a)

