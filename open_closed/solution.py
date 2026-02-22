def open_closed(s: str) -> bool:
    if s:
        caracteres= {
            "(": ")",
            "[": "]",
            "'": "'",
            '"': '"'
        }
        caracteres_inversee = {value: cle for cle, value in caracteres.items()}
        caracteres_ouverts = caracteres.keys()
        caracteres_fermes = caracteres.values()
        compteurs = {car: 0 for car in caracteres_ouverts}

        for c in s:
            if c in caracteres_ouverts and (c not in caracteres_fermes or compteurs[c] == 0):
                compteurs[c] += 1
            elif c in caracteres_fermes:
                ouvert = caracteres_inversee[c]
                if compteurs[ouvert] == 0:
                    return False
                else:
                    compteurs[ouvert] -= 1

        return all(compte == 0 for compte in compteurs.values())
    return False
