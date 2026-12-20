class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left=0
        right=len(nums)-1
        
        def recurssion(target,i,j,nums):
            if i>j:
                return -1
            mid=(i+j)//2
            if target==nums[mid]:
                return mid
            elif target>nums[mid]:
                return recurssion(target,mid+1,j,nums)
            elif target<nums[mid]:
                return recurssion(target,i,mid-1,nums)
            else:
                return -1
        return recurssion(target,left,right,nums)   

       


        