class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        a, b = 0, 0
        c, d = 0, 0
        
        for i in range(len(nums) - 1):
            a, b = b, max(b, nums[i]+a)
        
        for i in range(1, len(nums)):
            c, d = d, max(d, nums[i]+c)
        return max(b, d)
        