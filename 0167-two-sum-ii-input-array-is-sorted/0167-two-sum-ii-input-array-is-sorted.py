class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen={}
        for i in range(len(numbers)):
            diff=target-numbers[i]
            if diff in seen:
                return [seen[diff]+1,i+1]
            else:
                seen[numbers[i]]=i
        return []
        