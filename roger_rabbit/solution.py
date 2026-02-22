def roger_rabbit(n: int) -> list[str]:
    """
    Génère les représentations binaires des nombres de 1 à n.
    :param n: Entier naturel
    :return: Liste des nombres binaires sous forme de chaînes de caractères
    """
    result = []
    queue = ["1"]  # Utilisation d'une file pour générer les nombres binaires
    
    for _ in range(n):
        current = queue.pop(0)  # Récupération du premier élément
        result.append(current)  # Ajout au résultat
        
        # Génération des nombres binaires suivants
        queue.append(current + "0")
        queue.append(current + "1")
    
    return result
