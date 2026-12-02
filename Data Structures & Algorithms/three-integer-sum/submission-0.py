class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        seen = set()
        nums.sort()
    
        for i in range(len(nums)):
            current = nums[i] 
            # Use two-pointer to find if number exists in remaining in O(n)
            fp = i + 1
            bp = len(nums) - 1

            while fp < bp:
                if current + nums[fp] + nums[bp] == 0: # If zero, append
                    sol = (current, nums[fp], nums[bp])
                    if sol not in seen:
                        result.append(list(sol))
                        seen.add(sol)

                    bp -= 1
                    fp += 1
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
    


        