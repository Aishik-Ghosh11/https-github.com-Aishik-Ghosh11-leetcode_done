class Solution:
    def maxLength(self, nums: List[int]) -> int:
        list1 = []
        max_length = 1
        for right in range(len(nums)):
            list1.append(nums[right])
            while len(list1) > 1 and prod(list1) != gcd(*list1) * lcm(*list1):
                list1.pop(0)
            length = len(list1)
            if length > max_length:
                max_length = length
        
        return max_length