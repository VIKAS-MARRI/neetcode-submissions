# Definition for a binary tree node.
# class TreeNode:
#     def _init_(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        balanced=True
        def height(root):
            nonlocal balanced
            if root is None:
                return 0
            l=height(root.left)
            r=height(root.right)
            if abs(l-r) >1:
                balanced=False

            return 1+max(l,r)

        height(root)
        return balanced

            