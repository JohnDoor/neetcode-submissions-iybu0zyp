class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        for i in range(0,len(numbers)):
            for j in range(0,len(numbers)):
                if (numbers[i] + numbers[j]) == target:
                    index1 = min(i,j)+1
                    index2 = max(i,j)+1
        return [index1, index2]