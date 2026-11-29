class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr = 0
        best = nums[0]

        for n in nums:
            curr = max(n, curr + n)
            best = max(best, curr)

        return best