# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        ser = []
        def dfs(root):
            if not root:
                ser.append("n")
                return 
            
            ser.append(str(root.val))
            dfs(root.left)
            dfs(root.right)
        
        dfs(root)
        return ",".join(ser)

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        l = 0
        r = 0
        def dfs(data):
            nonlocal l
            nonlocal r
            if data[l] == "n":
                r += 2
                l += 2
                return None
            
            while data[r] != ",":
                r += 1

            root = TreeNode(int(data[l:r]))
            r += 1
            l = r

            root.left = dfs(data)
            root.right = dfs(data)

            return root

        tree = dfs(data)
        return tree

            


