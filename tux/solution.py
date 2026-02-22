from typing import List

def tux(numbers: List[int]) -> int:
    n = len(numbers)
    if n <= 1:
        return 0 if n == 1 else -1

    maxa = [-float('inf')] * n
    maxa[0] = -float('inf')
    for i in range(1, n):
        maxa[i] = max(maxa[i - 1], numbers[i - 1])

    mina = [float('inf')] * n
    mina[n - 1] = float('inf')
    for i in range(n - 2, -1, -1):
        mina[i] = min(mina[i + 1], numbers[i + 1])

    for i in range(n):
        if maxa[i] < numbers[i] and mina[i] >= numbers[i]:
            return i

    return -1