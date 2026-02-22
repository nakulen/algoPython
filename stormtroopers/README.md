# Filtrage des Nombres Uniques

## Description

Ce projet contient une fonction Python qui prend en entrée une liste de nombres entiers et retourne une nouvelle liste contenant uniquement les nombres qui apparaissent une seule fois dans la liste originale.

## Fonctionnalités

- Filtre les nombres uniques dans une liste.
- Retourne une nouvelle liste contenant uniquement les nombres uniques.
- Complexité en temps de \(O(n)\), où \(n\) est la longueur de la liste.

## Exemples

| Entrée                      | Sortie       |
|-----------------------------|--------------|
| `[1, 2, 3, 4, 5]`           | `[1, 2, 3, 4, 5]` |
| `[1, 2, 2, 3, 4, 4, 5]`     | `[1, 3, 5]`  |

## Solution

### Fonction `stormtroopers`

La fonction `stormtroopers` utilise un dictionnaire pour compter les occurrences de chaque nombre dans la liste. Voici comment elle fonctionne :

1. **Initialisation** : Crée un dictionnaire vide `count_dict` pour stocker le nombre d'occurrences de chaque nombre.
2. **Comptage des occurrences** : Parcourt la liste et incrémente le compteur pour chaque nombre dans le dictionnaire.
3. **Filtrage des nombres uniques** : Parcourt à nouveau la liste et ajoute les nombres ayant un compteur égal à 1 dans une nouvelle liste.

### Complexité

- **Temps** : \(O(n)\), car chaque nombre de la liste est traité deux fois (une fois pour le comptage et une fois pour le filtrage).
- **Espace** : \(O(n)\) dans le pire des cas, où tous les nombres sont uniques et doivent être stockés dans le dictionnaire.

## Utilisation

Pour utiliser la fonction, vous pouvez simplement l'appeler avec une liste de nombres entiers comme argument :

```python
result = stormtroopers([1, 2, 2, 3, 4, 4, 5])
print(result)  # Affiche [1, 3, 5]
