class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # idea: expand right until valid, shrink left until still valid
        t_permu = defaultdict(int)

        for i in t:
            t_permu[i] += 1
        
        s_permu_left_right = defaultdict(int)
        left, right = 0,0

        curr_len, min_len = 0, float('inf')
        res = ""

        need, have= len(t_permu), 0

        n = len(s)

        while right < n:
            if s[right] in t_permu:
                s_permu_left_right[s[right]] += 1
                if s_permu_left_right[s[right]] == t_permu[s[right]]:
                    have += 1
            # too strict
            # while s_permu_left_right == t_permu:
            while have == need:
                curr_len = right - left + 1
                if curr_len < min_len:
                    res = s[left:right+1]
                    min_len = curr_len

                if s[left] in t_permu:
                    s_permu_left_right[s[left]] -= 1
                    if s_permu_left_right[s[left]] < t_permu[s[left]]:
                        have -= 1
                left += 1
            right += 1
        return res