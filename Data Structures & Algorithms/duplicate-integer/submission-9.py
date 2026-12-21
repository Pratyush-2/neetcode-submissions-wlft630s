class Solution:
    def hasDuplicate(self, nums):
        sett = set()
        for i in range(len(nums)):
            if nums[i] in sett:
                return True
            sett.add(nums[i])
        return False