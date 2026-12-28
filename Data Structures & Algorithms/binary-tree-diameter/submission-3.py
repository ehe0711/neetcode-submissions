# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def findDiameter(root):
            nonlocal diameter
            if not root:
                return 0
            
            leftDiameter = findDiameter(root.left)
            rightDiameter = findDiameter(root.right)

            chain = leftDiameter + rightDiameter
            diameter = max(chain, diameter)

            return max(leftDiameter + 1, rightDiameter + 1) 
        
        findDiameter(root)
        return diameter
            
        