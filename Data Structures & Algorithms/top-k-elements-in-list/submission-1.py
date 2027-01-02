class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        freqs = [[] for _ in range(1 + len(nums))]

        for num, freq in count.items():
            freqs[freq].append(num)

        res = []

        for f in range(len(nums), 0, -1):
            for num in freqs[f]:
                res.append(num)

                if len(res) == k:
                    return res

        return res