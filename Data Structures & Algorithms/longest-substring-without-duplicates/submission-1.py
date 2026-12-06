class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        curr_seen = set()
        n = len(s)
        left, right = 0, 0

        curr_len, max_len = 0, 0

        while right < n:
            while s[right] in curr_seen:
                curr_seen.discard(s[left])
                left += 1
            curr_seen.add(s[right])
            
            curr_len = len(curr_seen)
            if curr_len >= max_len:
                max_len = curr_len
        
            right += 1
        return max_len