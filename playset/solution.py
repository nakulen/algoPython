def playset(s: str) -> bool:
    # Créer un ensemble pour stocker les caractères déjà vus
    caracteres_vus = set()
    
    # Parcourir chaque caractère de la chaîne
    for caractere in s:
        # Si le caractère est déjà dans l'ensemble, il y a un doublon
        if caractere in caracteres_vus:
            return True
        # Sinon, ajouter le caractère à l'ensemble
        caracteres_vus.add(caractere)
    
    # Si aucun doublon n'a été trouvé, retourner False
    return False


