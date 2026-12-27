# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxPath = float("-inf")

        def findPath(root):
            nonlocal maxPath

            if not root:
                return 0
            
            leftPath = findPath(root.left)
            rightPath = findPath(root.right)

            pathVal = root.val 
            if leftPath > 0:
                pathVal += leftPath
            if rightPath > 0:
                pathVal += rightPath

            maxPath = max(maxPath, pathVal)
            
            if leftPath <= 0 or rightPath <= 0:
                return pathVal

            minBranch = min(leftPath, rightPath)
            return pathVal - minBranch
        
        findPath(root)
        return maxPath

        