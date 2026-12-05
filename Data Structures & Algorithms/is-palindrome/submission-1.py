class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = "".join(char for char in s if char.isalpha()).lower()
        n = len(s)
        left, right = 0, n-1

        while left < right:
            if ord(s[left]) - ord('a') != ord(s[right]) - ord('a'):
                return False
            
            left += 1
            right -=1
        return True