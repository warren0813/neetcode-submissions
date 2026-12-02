class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):        # quick exit: different lengths can't be anagrams
            return False

        first = {}
        second = {}

        for ch in s:
            first[ch] = first.get(ch, 0) + 1
        for ch in t:
            second[ch] = second.get(ch, 0) + 1

        return first == second      # same as your if/else, just shorter