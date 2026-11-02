from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq = Counter(nums)
        return freq.most_common(1)[0][0]