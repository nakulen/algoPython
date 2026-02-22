# morning_sunshine

## Description

Cette fonction retourne un tableau contenant uniquement les éléments d'un tableau reçu qui sont strictement supérieurs à tous ceux situés après eux

## Fonction

Cette fonction prend en entrée un tableau d'entiers et retourne un nouveau tableau contenant uniquement les éléments qui sont strictement supérieurs à tous les éléments qui les suivent dans le tableau d'origine.

## Exemples

| Entrée  | Sortie |
|---------|--------|
| `[12, 3, 5, 2, 4]` | `[12, 5, 4]` |
| `[5, 4, 3, 2, 1]` | `[5, 4, 3, 2, 1]`|
| `[1, 2, 3, 4, 5]` | `[5]` |
	
	
	
## Structure générale de l'algorithme

1.  **Initialisation** :
    * Vérification si la liste numbers est vide
    * Créer un tableau vide `resultat` pour stocker les éléments résultants.
    * Initialiser `max_right` avec la plus petite valeur possible.
2.  **Parcours du tableau de la fin vers le début** :
    * Pour chaque élément `numbers[i]` en partant de la fin du tableau :
        * Si `numbers[i]` est strictement supérieur à `max_right` :
            * Ajouter `numbers[i]` au début du tableau `resultat`.
            * Mettre à jour `max_right` avec `numbers[i]`.
3.  **Retourner le résultat** :
    * Retourner le tableau `resultat`.

## Respect des contraintes

-   **Complexité O(n)** 
  1. **Initialisation** : La vérification si la liste est vide, la création d'une copie de la liste et l'initialisation des variables sont des opérations en \(O(1)\) ou \(O(n)\).
  2. **Première boucle** : La recherche de `max_right` parcourt chaque élément de la liste, ce qui est en \(O(n)\).
  3. **Deuxième boucle** : Le parcours de la liste de la fin vers le début et les opérations de comparaison et de mise à jour sont également en \(O(n)\).
  4. **Retour du résultat** : L'inversion de la liste `result` est en \(O(n)\) dans le pire des cas.





