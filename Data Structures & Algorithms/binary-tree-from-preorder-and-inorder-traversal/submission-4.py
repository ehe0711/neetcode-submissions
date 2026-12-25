# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indicies = {}

        for index, value in enumerate(inorder):
            indicies[value] = index
        
        def build(l, r):
            nonlocal i
            if l > r:
                return None

            current = preorder[i]
            i += 1
            current_node = TreeNode(val=current)
            current_index = indicies[current]

            buildLeft = build(l, current_index - 1)
            buildRight = build(current_index + 1, r)

            current_node.left = buildLeft
            current_node.right = buildRight

            return current_node
        
        l = 0
        r = len(preorder) - 1
        i = 0

        tree = build(l, r)
        return tree


            
        
        




       
        

    
        