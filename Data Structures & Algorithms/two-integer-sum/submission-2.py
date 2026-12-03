from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = defaultdict(list)

        for i, num in enumerate(nums):
            complement = target - num
            
            if complement not in seen:
                seen[num].append(i)

            else:
                return [seen[complement][0], i]
        return []