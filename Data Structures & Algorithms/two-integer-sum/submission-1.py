class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = {}
        for i, a in enumerate(nums):
            complement = target - a
            if complement in complements:
                return [complements[complement], i]
            complements[a] = i
        

        