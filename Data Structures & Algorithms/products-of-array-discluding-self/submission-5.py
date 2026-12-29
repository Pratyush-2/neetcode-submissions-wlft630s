class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefix = 1
        sufix = 1
        ans = [1] * len(nums)
        for i in range(len(nums)):
            ans[i] = prefix
            prefix *= nums[i]
        for i in range(len(nums)-1,-1,-1):
            ans[i] *= sufix
            sufix *= nums[i]
        return ans


