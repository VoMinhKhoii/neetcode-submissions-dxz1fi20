class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        
        for i,num in enumerate(nums):
            seen[num] += 1 # 3:2 -> 3 appears twice

        bucket = [[] for _ in range(len(nums) + 1)]
        
        for keys, values in seen.items():
            bucket[values].append(keys)
        
        res = []

        for i in reversed(bucket):
            if len(res) < k:
                res.extend(i)
        return res
