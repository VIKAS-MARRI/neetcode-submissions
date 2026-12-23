# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        def bfs(root):
            if root is None:
                return []
            queue = deque([root])
            result = []
            while queue:
                level = []
                for i in range(len(queue)):
                    curr = queue.popleft()
                    if curr:
                        level.append(curr.val)
                        queue.append(curr.left)
                        queue.append(curr.right)
                    else:
                        level.append(None)
                result.append(level)
            return result 

            
        if bfs(p) == bfs(q):
            return True
        else:
            return False
