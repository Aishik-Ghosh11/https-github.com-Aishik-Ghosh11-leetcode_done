class Solution:
    def canAliceWin(self, n: int) -> bool:
        remove = 10
        while n >= remove:
            n -= remove
            remove -= 1
        return remove % 2 == 1