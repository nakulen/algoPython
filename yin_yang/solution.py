def yin_yang(s: str) -> bool:
    pile = []
    caracteres = {
        ')': '(',
        ']': '[',
        "'": "'",
        '"': '"'
    }

    for caractere in s:
        if caractere in '([{\'"':
            if pile and caractere == "'" and pile[-1] == "'":
                pile.pop()
            elif pile and caractere == '"' and pile[-1] == '"':
                pile.pop()
            else:
                pile.append(caractere)
        elif caractere in ')]\'"':
            if not pile or pile[-1] != caracteres[caractere]:
                return False
            pile.pop()

    return not pile 

    return not pile