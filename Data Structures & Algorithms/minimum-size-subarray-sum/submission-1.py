class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l, r = 0, 0
        curr_sum = 0
        min_len = float('inf')

        while r < len(nums):
            curr_sum += nums[r]

            while curr_sum - nums[l] >= target and l <= r:
                curr_sum -= nums[l]
                l += 1
            
            if curr_sum >= target:
                min_len = min(min_len, r - l + 1)
            
            r += 1

        return min_len if min_len != float('inf') else 0