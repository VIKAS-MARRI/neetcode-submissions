class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        total=0
        for i in range(1,n):
            left=height[:i]
            right=height[i:]
            leftmax=max(left)
            rightmax=max(right)
            if height[i]<leftmax and height[i]<rightmax:
                total+=min(leftmax,rightmax)-height[i]
        return total

        