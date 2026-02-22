def yulaw(s: str) -> str:
    # Ensemble pour stocker les caractères uniques
    caracteres_vus = set()
    # Liste pour accumuler les caractères uniques
    resultat = []

    # Parcourir chaque caractère de la chaîne
    for caractere in s:
        # Si le caractère n'a pas encore été vu, l'ajouter au résultat
        if caractere not in caracteres_vus:
            resultat.append(caractere)
            caracteres_vus.add(caractere)

    # Joindre la liste en une chaîne et retourner le résultat
    return ''.join(resultat)
