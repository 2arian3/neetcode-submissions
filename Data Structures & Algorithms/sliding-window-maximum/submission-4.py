class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        maximums = []
        window = deque([])

        for i, num in enumerate(nums):
            while window and nums[window[-1]] < num:
                window.pop()

            window.append(i)

            if i - window[0] + 1 > k:
                window.popleft()

            if i + 1 >= k:
                maximums.append(nums[window[0]])
            

        return maximums