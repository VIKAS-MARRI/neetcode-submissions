# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxi=float('-inf')
        def solve(root):
            nonlocal maxi
            if root is None:
                return 0
            l=max(0,solve(root.left))
            r=max(0,solve(root.right))
            maxi=max(maxi,root.val+l+r)
            return root.val+max(l,r)
        solve(root)
        return maxi



            

        