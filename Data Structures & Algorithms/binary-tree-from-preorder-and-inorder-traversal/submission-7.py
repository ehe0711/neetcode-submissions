# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        idxPre = idxIn = 0
        
        def dfs(limit):
            nonlocal idxPre, idxIn
            if idxPre >= len(preorder):
                return None
            if inorder[idxIn] == limit:
                idxIn += 1
                return None

            root = TreeNode(preorder[idxPre])
            idxPre += 1
            root.left = dfs(root.val)
            root.right = dfs(limit)

            return root

        tree = dfs(float("inf"))   
        return tree
            