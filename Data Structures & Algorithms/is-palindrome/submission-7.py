class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = ""

        for char in s:
            if char.isalnum():
                clean += char.lower()

        s = clean

        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] != s[right]:
                return False
            left = left + 1
            right = right - 1

        return True