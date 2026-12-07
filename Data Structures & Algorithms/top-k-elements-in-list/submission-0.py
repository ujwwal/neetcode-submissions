from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)

        def get_score(x):
            return count[x]

        sorted_nums = sorted(count.keys(), key=get_score, reverse=True)
        return sorted_nums[:k]