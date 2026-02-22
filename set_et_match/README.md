# set_et_match

## Description

La fonction set_et_match détermine si, parmi un tableau de nombres entiers, il existe deux nombres dont la somme est égale à un nombre donné.

## Fonction

- La fonction set_et_match prend en entrée un tableau de nombres entiers et un nombre entier cible.
- Elle renvoie True si deux nombres du tableau peuvent être additionnés pour obtenir le nombre cible.
- Elle renvoie False dans le cas contraire.
- La fonction a une complexité temporelle de O(n), où n est la longueur du tableau d'entrée.

## Exemples

| Entrée  | Sortie |
|---------|--------|
| `[1, 2, 3, 4, 5], 8` | `True` |
| `[1, 2, 3, 4, 5], 10` | `False`|
| `[2, 3, 5], 4` | `False` |
| `[2, 3, 5, 2], 4` | `True`|

## Solution

### Fonction `set_et_match`

1.  **Initialisation** :
    * Créer un ensemble vide `nombres_vus` pour stocker les nombres déjà rencontrés.
2.  **Parcours du tableau** :`
    * Pour chaque nombre i dans le tableau numbers:
        * Calculer calc comme étant n - i.
        * Vérifier si calc est présent dans l'ensemble nombres_vus.
        * Si calc est présent, retourner True car cela signifie qu'il existe deux nombres dans le tableau qui peuvent être additionnés pour obtenir n.
        * Sinon, ajouter i à l'ensemble nombres_vus
3.  **Fin du parcours** :
    * Si la boucle se termine sans trouver de paire, retourner False.
