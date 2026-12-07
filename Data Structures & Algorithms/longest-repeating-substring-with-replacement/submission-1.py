class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        curr_seen = defaultdict(int)
        n = len(s)
        left, right = 0, 0

        curr_len, max_len = 0, 0
        max_freq = 0

        while right < n:
            curr_len = (right - left) + 1
            
            curr_seen[s[right]] += 1
            max_freq = max(max_freq, curr_seen[s[right]])

            while curr_len - max_freq > k:
                curr_seen[s[left]] -= 1
                left += 1

                curr_len -= 1
                max_freq = max(curr_seen.values())

            max_len = max(max_len, curr_len)  

            right += 1
        return max_len