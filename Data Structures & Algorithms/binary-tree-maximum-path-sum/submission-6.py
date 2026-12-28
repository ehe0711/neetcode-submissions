# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float("-inf")

        def maxLocal(root):
            nonlocal res

            if not root:
                return 0
            
            leftBranch = maxLocal(root.left)
            rightBranch = maxLocal(root.right)
            
            maxLeft = max(leftBranch, 0)
            maxRight = max(rightBranch, 0)

            localSum = root.val + maxLeft + maxRight
            res = max(res, localSum)

            return max(0, leftBranch + root.val, rightBranch + root.val)
        
        maxLocal(root)
        return res
        