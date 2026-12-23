# Definition for a binary tree node.
# class TreeNode:
#     def _init_(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced=True
        def height(root):
            if root is None:
                return 0
            l=height(root.left)
            r=height(root.right)
            if abs(l-r) >1:
                self.balanced=False

            return 1+max(l,r)

        height(root)
        return self.balanced

            