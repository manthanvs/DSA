class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        i, j,  n = 0, 0, len(s)
        for ch in t:
            if ch == s[i]:
                i += 1
                if i == n:
                    return True
                if j < i:
                    j = i
                    continue
            elif i == j:
                # print(ch, s[i], s[j], i, j)
                j += 1
                if j == n:
                    return True
                continue
            if ch == s[j]:
                # print(ch, s[i], s[j], i, j)
                j += 1
                if j == n:
                    # print(1111)
                    return True
            # print(ch, s[i], s[j], i, j)
        return False