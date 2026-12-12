class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        a, b = 0, 1

        for i in range(n - 1, -1, -1):
            if s[i] == "0":
                a, b = b, 0

            elif i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
                a, b = b, a + b

            else:
                a, b = b, b

        return b