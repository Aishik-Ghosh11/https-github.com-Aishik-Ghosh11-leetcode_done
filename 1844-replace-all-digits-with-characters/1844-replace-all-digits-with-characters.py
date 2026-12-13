class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        lis = list(s)
        for i in range(1, n, 2):
            lis[i] = chr(ord(lis[i-1]) + int(lis[i]))
        
        return "".join(lis)
