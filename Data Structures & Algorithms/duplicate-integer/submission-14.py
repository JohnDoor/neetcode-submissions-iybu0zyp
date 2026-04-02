class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return False
        for idx, i in enumerate(nums[:-1]):
            for j in nums[idx+1:]:
                if i == j:
                    return True
        return False