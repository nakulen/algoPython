def little_boxes(s: str) -> str:
    count = [0] * 128  # Tableau fixe O(1)
    
    for char in s:
        count[ord(char)] += 1  # Comptage en O(n)
    
    result = []  # Liste temporaire pour construire le résultat
    
    for i in range(128):  
        result.extend([chr(i)] * count[i])  # Ajout caractère par caractère
    
    return "".join(result)  # Fusion en O(n)

# Exemple d'utilisation
sorted_string = little_boxes("little_boxes")
