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
        have, need = 0, len(t_map)

        for r in range(len(s)):
            s_map[s[r]] = s_map.get(s[r], 0) + 1
            if s[r] in t_map and s_map[s[r]] == t_map[s[r]]:
                have += 1
                need -= 1
            

            while need == 0:
                if r - l + 1 < min_len:
                    best_l = l
                    best_r = r
                    min_len = r - l + 1
                
                s_map[s[l]] -= 1
                if s[l] in t_map and s_map[s[l]] < t_map[s[l]]:
                    have -= 1
                    need += 1

                l += 1
                
        if min_len == float('inf'):
            return ""
        
        return s[best_l:best_r + 1]