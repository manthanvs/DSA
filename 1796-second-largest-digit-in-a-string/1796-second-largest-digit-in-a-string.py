import math
class Solution:
    def secondHighest(self, s: str) -> int:
        alpha_numeric_str = "1234567890"
        largest = -math.inf
        second_largest = -math.inf
        for c in s:
            if c in alpha_numeric_str:
                int_c = int(c)
                if int_c > largest:
                    second_largest = largest
                    largest = int_c
                elif int_c > second_largest and int_c < largest:
                    second_largest = int_c
        return second_largest if second_largest != -math.inf else -1