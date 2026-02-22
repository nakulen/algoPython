def daemon(numbers, k):
    pivot = numbers[k]
    
    # Vérifie si tous les éléments avant k sont inférieurs au pivot
    for i in range(k):
        if numbers[i] >= pivot:
            return False
    
    # Vérifie si tous les éléments après k sont supérieurs ou égaux au pivot
    for i in range(k + 1, len(numbers)):
        if numbers[i] < pivot:
            return False
    
    # Si toutes les conditions sont remplies, retourne True
    return True
