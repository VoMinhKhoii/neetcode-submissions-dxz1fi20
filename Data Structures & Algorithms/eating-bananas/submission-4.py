import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_rate = 0
        for i in piles:
            max_rate = max(max_rate, i)
        
        min_rate = 1
        res = max_rate

        while min_rate <= max_rate:
            mid = (max_rate + min_rate) // 2

            total_times = 0
            for i in piles:
                total_times += math.ceil(i / mid)
            
            if total_times >= h:
                min_rate = mid+1
            else:
                max_rate = mid-1
                res = min(res, mid)
        return res