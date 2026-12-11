from collections import Counter
from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter_list = Counter(nums)
        for num in counter_list:
            if counter_list[num] > 1:
                return True 
        return False