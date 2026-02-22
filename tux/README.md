# tux

## Description

Cette fonction détermine si le tableau est partitionné et retourner l'index d'un des pivots.

## Fonction

Cette fonction prend en entrée un tableau d'entiers et détermine s'il est partitionné. Si le tableau est partitionné, la fonction retourne l'index d'un des pivots. Si le tableau n'est pas partitionné, elle retourne -1.

## Exemples

| Entrée  | Sortie |
|---------|--------|
| `[100, 97, 101, 109, 111, 110]` | `2 ou 3` |
| `[116, 117, 120]` | `0, 1 ou 2`|
| `[97, 98, 97, 99, 117, 108, 101]` | `0 ou 3` |
	
## Structure générale de l'algorithme

1.  **Initialisation** :
    * Vérification de la longueur du tableau d'entrée `numbers`.
    * Si la longueur est inférieure ou égale à 1, on gère les cas de base : retourne 0 si la longueur est 1, et -1 si la longueur est 0.
    * Création de deux tableaux de la même taille que `numbers` : `max` et `min`.
    * Initialisation du premier élément de `max` à `-float('inf')`.
    * Initialisation du dernier élément de `min` à `float('inf')`.
2.  **Parcours du tableau** :
    * Parcours du tableau `numbers` de l'index 1 jusqu'à la fin.
        * Pour chaque index `i`, `max[i]` est calculé comme le maximum entre `max[i-1]` (le maximum des éléments précédents) et `numbers[i-1]` (l'élément précédent).
        * Parcours du tableau `numbers` de l'avant-dernier élément (index `n-2`) jusqu'au début (index 0).
        * Pour chaque index `i`, `min[i]` est calculé comme le minimum entre `min[i+1]` (le minimum des éléments suivants) et `numbers[i+1]` (l'élément suivant).
    * Parcours du tableau `numbers` de l'index 0 jusqu'à la fin.
    * Pour chaque index `i`, on vérifie si l'élément `numbers[i]` est un pivot en comparant :
        * Si `max[i] < numbers[i]` (tous les éléments précédents sont strictement inférieurs à `numbers[i]`).
        * Et si `min[i] >= numbers[i]` (tous les éléments suivants sont supérieurs ou égaux à `numbers[i]`).
3.  **Retourner le résultat** :
    * Si ces deux conditions sont vérifiées pour un index `i`, alors `i` est l'index d'un pivot, et la fonction retourne cet index.
    * Si la boucle se termine sans trouver de pivot, la fonction retourne -1.

## Respect des contraintes

-   **Complexité O(n)** 
  1. **Initialisation** : La vérification de la longueur de la liste et la création des tableaux `maxa` et `mina` sont des opérations en \(O(n)\).
  2. **Première boucle** : Le calcul de `maxa` parcourt chaque élément de la liste, ce qui est en \(O(n)\).
  3. **Deuxième boucle** : Le calcul de `mina` parcourt chaque élément de la liste, ce qui est en \(O(n)\).
  4. **Troisième boucle** : La recherche du pivot parcourt chaque élément de la liste, ce qui est en \(O(n)\).
