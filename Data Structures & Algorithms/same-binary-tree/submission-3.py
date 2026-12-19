# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if not p and not q:
            return True
        elif (p and q) and (p.val == q.val):
            return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        else:
            return False
        """
        queue = deque([(p, q)])

        while queue:
            current_p, current_q = queue.popleft()

            if not (current_p or current_q):
                continue
            
            elif (not current_p and current_q) or (current_p and not current_q):
                return False
            
            # If current isn't the same value, return False
            elif current_p.val != current_q.val:
                return False
            queue.extend([(current_p.right, current_q.right), (current_p.left, current_q.left)])
            
         
        return True
        """


        