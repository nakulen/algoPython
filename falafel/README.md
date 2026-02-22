Falafel - Vérification de Permutation Palindromique

## Description
Ce projet implémente une fonction Python qui détermine si une permutation d'une chaîne de caractères peut former un palindrome.

## Fonctionnalités
- Vérifie si une permutation des caractères de la chaîne peut être un palindrome.
- Assure une complexité en temps de O(n), où n est la longueur de la chaîne.
- Retourne `True` si une permutation palindrome existe, sinon `False`.

## Exemples
Entrée : "falafel"
Sortie : `True` (car "lfaeafl" est un palindrome)

Entrée : "abc"
Sortie : `False`

## Solution
### Fonction `can_form_palindrome`
La fonction effectue les vérifications suivantes :
- Compte le nombre d'occurrences de chaque caractère.
- Vérifie qu'au plus un caractère a une occurrence impaire, condition nécessaire pour former un palindrome.

## Complexité
- **Temps** : O(n), car chaque caractère est compté une seule fois.
- **Espace** : O(1), car seules 26 lettres (ou 128 caractères ASCII) sont stockées au maximum.

## Utilisation
Tester la fonction avec une chaîne de caractères comme suit :

```python
print(can_form_palindrome("falafel"))  # Affiche True
print(can_form_palindrome("abc"))      # Affiche False
