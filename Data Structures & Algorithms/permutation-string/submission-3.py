class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_permu = defaultdict(int)

        for i in s1:
            s1_permu[i] += 1
        
        s2_permu_left_right = defaultdict(int)
        left, right = 0,0

        n = len(s2)

        while right < n:
            while s2[right] in s1_permu and s2_permu_left_right[s2[right]] < s1_permu[s2[right]]:
                s2_permu_left_right[s2[right]] += 1

                if (right - left + 1) == len(s1):
                    return True
                right += 1

            s2_permu_left_right = defaultdict(int)
            s2_permu_left_right[s2[right]] += 1

            right += 1
            left = right
            
        return False