# Vérification des Parenthèses, Crochets et Guillemets

## Description

Ce projet contient une fonction Python qui vérifie si une chaîne de caractères contenant des parenthèses, crochets ou guillemets est bien formée. Cela signifie que chaque caractère "ouvrant" doit avoir un caractère "fermant" correspondant situé après lui dans la chaîne, et inversement.

## Fonctionnalités

- Vérifie les parenthèses `()`, crochets `[]`, et guillemets simples `''` et doubles `""`.
- Retourne `True` si la chaîne est bien formée, sinon `False`.
- Complexité en temps de \(O(n)\), où \(n\) est la longueur de la chaîne.

## Exemples

| Entrée  | Sortie |
|---------|--------|
| `()`    | `True` |
| `][`    | `False`|
| `([])`  | `True` |
| `(`     | `False`|
| `(()`   | `False`|
| `[(])`  | `True` |
| `[)`    | `False`|
| `""`    | `True` |
| `'"'`   | `False`|

## Solution

### Fonction `open_closed`

La fonction `open_closed` utilise une pile (stack) pour suivre les caractères ouvrants. Voici comment elle fonctionne :

1. **Initialisation** : Crée une pile vide.
2. **Parcours de la chaîne** : Pour chaque caractère :
   - Si c'est un caractère ouvrant (`(`, `[`, `'`, `"`), il est ajouté à la pile.
   - Si c'est un caractère fermant (`)`, `]`, `'`, `"`), la fonction vérifie si la pile n'est pas vide et si le dernier élément de la pile est le caractère ouvrant correspondant. Si c'est le cas, le caractère ouvrant est retiré de la pile. Sinon, la chaîne est mal formée.
3. **Vérification finale** : Si la pile est vide à la fin du parcours, cela signifie que tous les caractères ouvrants ont été correctement fermés. Sinon, la chaîne est mal formée.

### Complexité

- **Temps** : \(O(n)\), car chaque caractère de la chaîne est traité une seule fois.
- **Espace** : \(O(n)\) dans le pire des cas, où tous les caractères sont ouvrants et doivent être stockés dans la pile.

## Utilisation

Pour utiliser la fonction, vous pouvez simplement l'appeler avec une chaîne de caractères comme argument :

```python
result = open_closed("([])")
print(result)  # Affiche True
