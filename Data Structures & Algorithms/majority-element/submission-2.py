class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = {}

        for num in nums:
            if num in count:
                count[num] += 1
            else: count[num] = 1
            if count[num] > int(len(nums)/2):
                return num
        return -1