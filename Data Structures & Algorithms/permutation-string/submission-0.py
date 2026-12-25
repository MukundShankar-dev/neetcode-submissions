class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False
        
        l = 0
        r = len(s1) - 1

        s1_freq = {}
        for c in s1:
            s1_freq[c] = s1_freq.get(c, 0) + 1

        s2_freq = {}
        for i in range(l,r+1):
            s2_freq[s2[i]] = s2_freq.get(s2[i], 0) + 1
        
        while r < len(s2):
            if s1_freq == s2_freq:
                return True
            else:
                s2_freq[s2[l]] -= 1
                if s2_freq[s2[l]] == 0:
                    del s2_freq[s2[l]]
                l += 1
                r += 1
                if r == len(s2):
                    break
                s2_freq[s2[r]] = s2_freq.get(s2[r], 0) + 1
        
        return False