# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter = 0

        def heightOfEachBranch(root):
            nonlocal diameter

            if not root:
                return 0
            
            leftHeight = heightOfEachBranch(root.left) 
            rightHeight = heightOfEachBranch(root.right) 

            diameter = max(diameter, leftHeight + rightHeight)

            return max(leftHeight, rightHeight) + 1
        
        heightOfEachBranch(root)
        return diameter
        


            

            

        

        

        