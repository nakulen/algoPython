# yin_yang

## Description

Cette fonction vérifie si une chaîne de caractères donnée, contenant des parenthèses, des crochets et des guillemets (simples ou doubles), s'assurer que chaque caractère "ouvrant" de la chaîne possède bien un caractère "fermant" correspondant situé après lui dans la chaîne et que les paires de caractères correspondants sont correctement imbriquées.

## Fonction

- Vérifie les parenthèses `()`, crochets `[]`, et guillemets simples `''` et doubles `""`.
- Retourne `True` si la chaîne est bien formée, sinon `False`.

## Exemples

| Entrée  | Sortie |
|---------|--------|
| `()`    | `True` |
| `][`    | `False`|
| `([])`  | `True` |
| `(`     | `False`|
| `(()`   | `False`|
| `[(])`  | `False` |
| `[)`    | `False`|
| `""`    | `True` |
| `'"'`   | `False`|

## Structure générale de l'algorithme

1.  **Initialisation :**
    * Une pile (`pile`) est utilisée pour stocker les caractères ouvrants rencontrés.
    * Un dictionnaire (`correspondances`) associe chaque caractère fermant à son caractère ouvrant correspondant.

2.  **Parcours de la chaîne :**
    * Chaque caractère de la chaîne est parcouru.
    * Si le caractère est un caractère ouvrant, il est ajouté à la pile.
    * Si le caractère est un caractère fermant, on vérifie :
        * Si la pile est vide ou si le dernier caractère ouvrant de la pile ne correspond pas au caractère fermant actuel, la chaîne n'est pas correctement imbriquée.
        * Sinon, le dernier caractère ouvrant est retiré de la pile.

3.  **Fin du parcours :**
    * Si la pile est vide à la fin du parcours, la chaîne est correctement imbriquée.
    * Sinon, la chaîne n'est pas correctement imbriquée.

## Respect des contraintes
-   **Complexité 0(n)**

