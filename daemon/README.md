# Daemon - Vérification de Pivot dans un Tableau

## Description

Ce projet implémente une fonction Python qui détermine si un tableau est partitionné autour d'un pivot situé à un index donné.

## Fonctionnalités

Vérifie si un élément donné dans un tableau est un pivot valide.

Assure une complexité en temps de O(n), où n est la longueur du tableau.

Retourne True si le tableau est partitionné correctement autour du pivot, sinon False.

## Exemples


[100, 97, 101, 109, 111, 110], 1

False

[100, 97, 101, 109, 111, 110], 2

True

[100, 97, 101, 109, 111, 110], 3

True

## Solution

Fonction daemon :La fonction daemon effectue les vérifications suivantes :

Comparaison des éléments avant l'index k :

Tous les éléments doivent être strictement inférieurs à numbers[k].

Comparaison des éléments après l'index k :

Tous les éléments doivent être supérieurs ou égaux à numbers[k].


## Complexité

Temps : O(n), car chaque élément du tableau est parcouru une seule fois.

Espace : O(1), car aucun espace mémoire supplémentaire n'est utilisé.

## Utilisation

Tester la fonction avec un tableau d'entiers et un index k comme suit :

numbers = [100, 97, 101, 109, 111, 110]
k = 2
print(daemon(numbers, k))  # Affiche True

