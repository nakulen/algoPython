from typing import List

def set_et_match(numbers: List[int], n: int) -> bool:
    nombres_vus = set()
    for i in numbers:
        calc = n - i
        if calc in nombres_vus:
            return True
        nombres_vus.add(i)
    return False


