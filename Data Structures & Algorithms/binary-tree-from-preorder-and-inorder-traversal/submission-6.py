# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indicies = {value: index for index, value in enumerate(inorder)}
        l, r = 0, len(preorder) - 1
        i = 0

        def dfs(l, r):
            nonlocal i
            if l > r:
                return None

            node = TreeNode(preorder[i])
            i += 1
            index = indicies[node.val]
            node.left = dfs(l, index - 1)
            node.right = dfs(index + 1, r)

            return node

        tree = dfs(l, r)   
        return tree
            