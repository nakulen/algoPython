# Rotation d'un Tableau vers la Gauche

## Description

Ce projet contient une fonction Python qui effectue `k` rotations vers la gauche sur un tableau d'entiers. Une rotation consiste à décaler chaque élément d'un cran vers la gauche, le premier élément devenant le dernier.

## Fonctionnalités

- Effectue `k` rotations vers la gauche sur un tableau.
- Gère les cas où `k` est supérieur à la longueur du tableau.
- Complexité en temps de \(O(n)\), où \(n\) est la longueur du tableau.

## Exemples

| Entrée                      | Sortie       |
|-----------------------------|--------------|
| `[0, 1, 2, 3]`, `1`         | `[1, 2, 3, 0]` |
| `[0, 1, 2, 3]`, `2`         | `[2, 3, 0, 1]` |

## Solution

### Fonction `do_a_barrel_roll`

La fonction `do_a_barrel_roll` utilise la technique de découpage de liste pour effectuer les rotations. Voici comment elle fonctionne :

1. **Calcul de `k` modulo `n`** : Pour gérer les cas où `k` est plus grand que la longueur du tableau `n`, on utilise `k % n`. Cela permet de réduire le nombre de rotations nécessaires.
2. **Découpage et concaténation** : La liste est découpée en deux parties :
   - `numbers[k:]` : Les éléments à partir de l'index `k` jusqu'à la fin.
   - `numbers[:k]` : Les éléments du début jusqu'à l'index `k`.
   - Ces deux parties sont ensuite concaténées pour former la nouvelle liste rotée.

### Complexité

- **Temps** : \(O(n)\), car le découpage et la concaténation de la liste se font en temps linéaire.
- **Espace** : \(O(n)\), car une nouvelle liste de même taille est créée.

## Utilisation

Pour utiliser la fonction, vous pouvez simplement l'appeler avec un tableau d'entiers et un nombre de rotations `k` comme arguments :

```python
result = do_a_barrel_roll([0, 1, 2, 3], 2)
print(result)  # Affiche [2, 3, 0, 1]
