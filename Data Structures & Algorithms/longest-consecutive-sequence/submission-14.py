class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))

        if not nums:
            return 0

        count = 1
        maxi = 1

        for i in range(1, len(nums)):
            if nums[i] - 1 == nums[i-1]:
                count += 1
            else:
                count = 1

            maxi = max(maxi, count)

        return maxi
        