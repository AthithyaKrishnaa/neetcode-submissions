class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        count=1
        max_count=1
        
        if not nums:
            return 0
        for i in range(1,len(nums)):
            if nums[i]-1==nums[i-1]:
                count+=1
            else:
                count=1
            max_count=max(count,max_count)
        
        return max_count