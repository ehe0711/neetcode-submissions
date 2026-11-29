class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        sol = []
        forward_products = [1]
        backward_products = [1]
        for i in range(len(nums)):
            forward_products.append(forward_products[-1] * nums[i])
        
        for j in range(len(nums) -1, -1, -1):
            backward_products.append(backward_products[-1] * nums[j])

        for k in range(len(nums)):
            if k == 0:
                sol.append(backward_products[-2])
            
            elif k == len(nums) - 1:
                sol.append(forward_products[k])
            
            else:
                solution = backward_products[-k-2] * forward_products[k]
                sol.append(solution)


        return sol
        