class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        target_nums = {}
        for i,n in enumerate(nums):
            complement = target - n
            if complement in target_nums:
                return [target_nums[complement],i]
            target_nums[n] = i