class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashmap = {}
        for i in s:
            hashmap[i] = hashmap.get(i, 0) + 1

        d = sorted(hashmap, key = hashmap.get)
        if len(d) - k <= 0:
            return 0
        else:
            return sum(hashmap[char] for char in d[:len(d)-k])