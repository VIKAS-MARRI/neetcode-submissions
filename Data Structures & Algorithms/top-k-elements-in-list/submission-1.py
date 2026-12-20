class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort()
        
        freq = {}
        count = 1
        
        for i in range(1, len(nums)):
            if nums[i] == nums[i-1]:
                count += 1
            else:
                freq[nums[i-1]] = count
                count = 1
        
        freq[nums[-1]] = count  

        sorted_freq = sorted(freq, key=freq.get, reverse=True)
        
        return sorted_freq[:k]