def stormtroopers(numbers: list) -> list:
    count_dict = {}
    
    # Compter les occurrences
    for num in numbers:
        count_dict[num] = count_dict.get(num, 0) + 1
    
    # Retourner les nombres uniques
    return [num for num in numbers if count_dict[num] == 1]

