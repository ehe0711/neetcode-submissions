class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
    
        for i in range(len(nums)):
            current = nums[i] 

            # If current > 0, all to right are + so none equal zero
            if current > 0:
                return result

            # No new solutions for num same as previous
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # Use two-pointer to find if two matching numbers exist 
            fp = i + 1
            bp = len(nums) - 1

            while fp < bp:
                if current + nums[fp] + nums[bp] == 0: # If zero, append
                    result.append([current, nums[fp], nums[bp]])
                    
                    while fp < bp and nums[fp] == nums[fp+1]:
                        fp += 1

                    while fp < bp and nums[bp] == nums[bp-1]:
                        bp -= 1
                    
                    fp += 1
                    bp -=1
        
                    continue     

                # If greater than zero, move bp back one
                if current + nums[fp] + nums[bp] > 0: 
                    bp -= 1
                    continue

                # If less than zero, move fp up one
                if current + nums[fp] + nums[bp] < 0:
                    fp += 1
                    continue

        return result
    


        