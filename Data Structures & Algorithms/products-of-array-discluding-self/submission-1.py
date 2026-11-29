class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol = []
        left = 1

        for num in nums:
            sol.append(left)
            left *= num
        
        right = 1
        for i in range(len(nums) - 1, -1, -1):
            sol[i] *= right
            right *= nums[i]
        
        return sol
        


        