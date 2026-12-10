class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Find inflection point 
        lp = 0
        rp = len(nums) - 1

        while rp > lp:
            mp = (lp + rp) // 2

            if nums[mp] > nums[-1]:
                lp = mp + 1      
            else:
                rp = mp
        
        
        # Determine which half works
        if target > nums[-1]:
            left_finder = 0
            right_finder = rp - 1
        else:
            left_finder = rp
            right_finder = len(nums) - 1
        
        # Find target
        while left_finder <= right_finder:
            mp = (left_finder + right_finder) // 2
            if nums[mp] == target:
                return mp
            
            if nums[mp] < target:
                left_finder = mp + 1
            
            else:
                right_finder = mp - 1
                print(right_finder)
        
        return -1
        
            
        






        
        