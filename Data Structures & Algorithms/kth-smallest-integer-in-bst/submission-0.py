# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        sorted_list = []

        def depthFirst(root):
            if not root:
                return None
            
            depthFirst(root.left)           
            sorted_list.append(root.val)
            depthFirst(root.right)

        depthFirst(root)
        return sorted_list[k-1]

        