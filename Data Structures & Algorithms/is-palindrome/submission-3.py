class Solution:
    def isPalindrome(self, s: str) -> bool:
        p = ''.join(filter(str.isalnum, s))
        p = p.lower()

        l, r = 0, len(p) - 1
        
        while l <= r:
            if p[l] != p[r]:
                return False
            l += 1
            r -= 1
        
        return True
