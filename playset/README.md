# Playset-Vérification si une chaîne contient des doublons.

## Description

Ce projet implémente une fonction Python qui vérifie si une chaîne de caractères contient des doublons.

## Fonctionnalités

Vérifie la présence de doublons dans une chaîne donnée.

Assure une complexité en temps de O(n), où n est la longueur de la chaîne.

Retourne True si des doublons sont présents, sinon False.

## Exemples

"abcde"

False

"abbcdde"

True

"abcdeab"

True

## Solution

Fonction playset

La fonction playset effectue les vérifications suivantes :

Utilisation d'un ensemble (set) pour stocker les caractères déjà vus.

Parcours de la chaîne et vérification si un caractère est déjà présent dans l'ensemble.

Retour immédiat de True en cas de doublon.

Si aucun doublon n'est trouvé, retourne False.

## Complexité

Temps : O(n), car chaque caractère est traité une seule fois.

Espace : O(n), dans le pire des cas où tous les caractères sont uniques.

## Utilisation

Saisissez une chaîne et obtenez le résultat immédiatement :
print(playset(input("Entrez une chaîne : ")))
