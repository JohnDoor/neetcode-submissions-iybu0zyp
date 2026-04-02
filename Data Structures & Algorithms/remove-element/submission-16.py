class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        replace_array = []
        for n in nums:
            if n == val:
                pass
            else:
                replace_array.append(n)
        for i in range(len(replace_array)):
            nums[i] = replace_array[i]
        return len(replace_array)