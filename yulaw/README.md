# Yulaw - Suppression des Doublons dans une Chaîne de Caractères

## Description

C'est une fonction qui supprime les doublons dans une chaîne de caractères tout en respectant une complexité temporelle de O(n), où `n` est la longueur de la chaîne d'entrée. L'ordre des caractères dans la chaîne retournée peut varier

## Objectif

Une fonction qui reçoit en paramètre une chaîne de caractères et renvoie une nouvelle chaîne contenant uniquement les caractères uniques, sans doublons.


## Fonctionnalités

- Prend en entrée une chaîne de caractères.
- Retourne une nouvelle chaîne contenant les caractères uniques, sans doublons.
- Assure une complexité en temps de O(n).

## Exemples

| Entrée                | Sortie       |
|-----------------------|--------------|
| `"abcde"`             | `"abcde"`    |
| `"abbcdde"`           | `"abcde"`    |
| `"abcdeab"`           | `"abcde"`    |
| `"GABELAWGABRIELYULAW"` | `"GABELWRIYU"` |



mon terminal :
rabab_miri@debian12:~/ETNA/group-1048815/yulaw$ python3 solution.py

Entrez une chaîne de caractères : abbccde

Chaîne sans doublons : abcde



## Solution

La fonction `yulaw` prend en entrée une chaîne de caractères et construit une nouvelle chaîne en supprimant tous les doublons. Pour cela, elle utilise un ensemble qui permet de stocker les caractères déjà rencontrés. Lors du parcours de la chaîne, chaque caractère est ajouté au résultat uniquement s'il n'a pas encore été rencontré. Cette approche garantit que chaque caractère apparaît une seule fois dans la chaîne de sortie.



# Exemple d'utilisation
if __name__ == "__main__":

    chaine = input("Entrez une chaîne de caractères : ")

    resultat = yulaw(chaine) 
    
    print("Chaîne sans doublons :", resultat)

