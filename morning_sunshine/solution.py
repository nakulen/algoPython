from typing import List


def morning_sunshine(numbers: List[int]) -> List[int]:
     if not numbers:
        return []
     else:
        lnumbers = numbers
        result = []
        last_val = len(lnumbers) - 1
        max_right = None
        for max_right_search in lnumbers:
            max_right = max_right_search
        result.append(max_right)
        lenght = len(lnumbers) - 2
        for i in range(lenght, -1, -1):
            if lnumbers[i] > max_right:
                result.append(lnumbers[i])
                max_right = lnumbers[i]
        return result[::-1]
