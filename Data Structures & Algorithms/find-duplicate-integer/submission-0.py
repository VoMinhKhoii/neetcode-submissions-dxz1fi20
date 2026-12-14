class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = 0
        for i in nums:
            if seen & (1 << i):
                return i
            seen |= 1 << i