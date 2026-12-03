from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = defaultdict(list)

        for i, num in enumerate(nums):
            dict[num].append(i)
            
        
        for i, num in enumerate(nums):
            complement = target - num
            if complement in dict:
                return [i, dict[complement][0]]
        return []