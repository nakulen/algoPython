# Little Boxes - Tri ASCII d'une Chaîne

## Description
Ce projet implémente une fonction Python qui trie une chaîne de caractères en suivant l'ordre ASCII.

## Fonctionnalités
- Trie une chaîne de caractères en respectant l'ordre ASCII.
- Assure une complexité en temps de O(n), où n est la longueur de la chaîne.
- Utilise une mémoire constante.

## Exemples
**Entrée** : "little_boxes"
**Sortie** : "_beeillosttx"

**Entrée** : "HelloWorld"
**Sortie** : "HWdellloor"

**Entrée** : "sorting"
**Sortie** : "ginorst"

**Entrée** : "123abcABC"
**Sortie** : "123ABCabc"

## Solution
### Fonction `little_boxes`
La fonction effectue les étapes suivantes :
- Compte les occurrences de chaque caractère ASCII (128 caractères possibles).
- Reconstruit la chaîne triée en utilisant ces occurrences.

## Complexité
- **Temps** : O(n), car chaque caractère est compté puis réassemblé une seule fois.
- **Espace** : O(1), car une liste de taille fixe (128) est utilisée pour stocker les occurrences.

