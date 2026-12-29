class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for d in range(1,len(nums)):
                if nums[d] == nums[d-1]:
                    return True

        return False