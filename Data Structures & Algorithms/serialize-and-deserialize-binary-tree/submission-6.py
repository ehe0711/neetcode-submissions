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
        def dfs():
            nonlocal l
            if data[l] == "n":
                l += 2
                return None
        
            r = l
                
            while data[r] != ",":
                r += 1

            root = TreeNode(int(data[l:r]))
            l = r + 1

            root.left = dfs()
            root.right = dfs()

            return root

        tree = dfs()
        return tree

            


