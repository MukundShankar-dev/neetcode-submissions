class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) != len(t):
        #     return False
        
        # s_chars = defaultdict(int)
        # t_chars = defaultdict(int)

        # for i,c in enumerate(s):
        #     s_chars[c] += 1
        #     t_chars[t[i]] += 1

        # for k in s_chars:
        #     if t_chars[k] != s_chars[k]:
        #         return False
        # return True

        if len(s) != len(t):
            return False
        
        counts = [0] * 26
        for i in range(len(s)):
            counts[ord(s[i]) - ord('a')] += 1
            counts[ord(t[i]) - ord('a')] -= 1
        
        for val in counts:
            if val != 0:
                return False
        return True