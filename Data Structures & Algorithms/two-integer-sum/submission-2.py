class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {num: index for index, num in enumerate(nums)}

        res = []
        for i, num in enumerate(nums):
            if target - num in num_dict and num_dict[target - num] != i:
                return [i, num_dict[target - num]]

        return res