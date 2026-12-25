class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        
        l = 0
        
        t_map = {}
        for c in t:
            t_map[c] = t_map.get(c, 0) + 1
        
        s_map = {}

        min_len = float('inf')
        best_l, best_r = 0, 0

        for r in range(len(s)):
            s_map[s[r]] = s_map.get(s[r], 0) + 1

            while all(s_map.get(c, 0) >= count for c, count in t_map.items()):
                if r - l + 1 < min_len:
                    best_l = l
                    best_r = r
                    min_len = r - l + 1
                
                s_map[s[l]] -= 1
                l += 1
                
        if min_len == float('inf'):
            return ""
        
        return s[best_l:best_r + 1]