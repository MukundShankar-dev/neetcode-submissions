class Solution:
    def isPalindrome(self, s: str) -> bool:
        # if len(s) % 2 == 1:
        #     return False

        # s = s.strip().lower()
        s = ''.join(c for c in s if c.isalnum()).lower()
         
        l = 0
        r = len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        
        return True

