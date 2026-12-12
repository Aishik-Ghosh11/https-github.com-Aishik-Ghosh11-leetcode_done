class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        return min(map(sub, nlargest(3, nums), reversed(nsmallest(3, nums))))