class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(s):
            if not s:
                return True 
            if len(s) % 2 == 0:
                return s[:len(s) // 2] == s[len(s)//2:][::-1]
            else:
                return s[:len(s) // 2] == s[len(s)//2 + 1:][::-1]
        i = 0
        while i < len(s) // 2:
            # i, i + 1  ... len(s) - 2 - i, len(s) - i - 1 
            if s[i] != s[len(s) - i - 1]:
                return isPalindrome(s[i: len(s) - i - 1 ]) or isPalindrome(s[i + 1: len(s) - i ])
            i += 1
        return True