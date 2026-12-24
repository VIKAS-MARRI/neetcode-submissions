# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root is None:
            return ""
        queue=deque([root])
        result=[]
        while queue:
            node=queue.popleft()
            if node is None:
                result.append("N")
                continue
            result.append(str(node.val))
            queue.append(node.left)
            queue.append(node.right)
        return ",".join(result)
       
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data :
            return None
        values=data.split(",")
        root=TreeNode(int(values[0]))
        queue=deque([root])
        i=1
        while queue:
            node=queue.popleft()
            if values[i] != "N":
                left=TreeNode(int(values[i]))
                node.left=left
                queue.append(node.left)
            i+=1
            if values[i] != "N":
                right=TreeNode(int(values[i]))
                node.right=right
                queue.append(node.right)
            i+=1
        return root



        
        