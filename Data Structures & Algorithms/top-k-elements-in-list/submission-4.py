from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter_nums = Counter(nums)
        sorted_keys = sorted(counter_nums, key=counter_nums.get, reverse = True)
        result = sorted_keys[:k]
        return result