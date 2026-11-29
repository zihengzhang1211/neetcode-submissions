class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        parenthesis = {")": "(", "]": "[", "}": "{"}
        for char in s:
            if char in parenthesis.values():
                stack.append(char)
            else:
                if len(stack) == 0 or parenthesis[char] != stack[-1]:
                    return False
                stack.pop()
        return len(stack) == 0