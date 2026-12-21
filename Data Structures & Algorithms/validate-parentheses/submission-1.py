class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        d = {")": "(", "}": "{", "]":"["}
        for i in range(len(s)):
            if s[i] in d:
                if not stack or stack.pop() != d[s[i]]:
                    return False
                
            else:
                stack.append(s[i])
        return not stack