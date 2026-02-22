Roger Rabbit - Génération de Nombres Binaires

## Description
Ce projet implémente une fonction Python qui génère les représentations binaires de tous les nombres de 1 à n sans utiliser de conversion de base.

## Fonctionnalités
- Génère les représentations binaires de 1 à n sous forme de chaînes de caractères.
- Assure une complexité en temps de O(n), où n est l'entier reçu en paramètre.
- Retourne une liste contenant les nombres binaires dans l'ordre croissant.

## Exemples
Entrée : `2`
Sortie : `["1", "10"]`

Entrée : `4`
Sortie : `["1", "10", "11", "100"]`

## Solution
### Fonction `generate_binary`
La fonction effectue les étapes suivantes :
- Utilise une file (FIFO) pour générer les nombres binaires de manière séquentielle.
- Commence par "1", puis génère chaque nombre en ajoutant "0" et "1" à la file.

## Complexité
- **Temps** : O(n), car chaque nombre est généré une seule fois.
- **Espace** : O(n), car la file stocke temporairement les nombres en attente.

## Utilisation
Tester la fonction avec un entier n comme suit :

```python
print(generate_binary(2))  # Affiche ["1", "10"]
print(generate_binary(3))  # Affiche ["1", "10", "11"]
print(generate_binary(4))  # Affiche ["1", "10", "11", "100"]
