class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr = float('-inf')
        res = float('-inf')
        for n in nums:
            if curr < 0:
                curr = n
            else:
                curr = curr + n

            res = max(res, curr)

        return res
            

        