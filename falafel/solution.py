from collections import Counter

def falafel(s: str) -> bool:
    """
    Vérifie si une permutation de la chaîne peut former un palindrome.
    :param s: Chaîne de caractères ASCII
    :return: True si une permutation est un palindrome, sinon False
    """
    # Compter les occurrences de chaque caractère
    char_counts = Counter(s)
    
    # Vérifier le nombre de caractères ayant une occurrence impaire
    odd_count = sum(1 for count in char_counts.values() if count % 2 != 0)
    
    # Une chaîne peut être un palindrome si elle a au plus un caractère avec une occurrence impaire
    return odd_count <= 1

# Exemples de test
if __name__ == "__main__":
    print(falafel("falafel"))  # True
    print(falafel("abc"))      # False
