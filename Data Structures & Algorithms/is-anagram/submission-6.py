class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):        # quick exit: different lengths can't be anagrams
            return False

        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            count[ch] = count.get(ch, 0) - 1
            if count[ch] < 0:
                return False

        return True