class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #  freq_map = [0] * 26
        # max_len = 0
        # l = 0
        
        # for r in range(len(s)):
        #     s_pos = ord(s[r]) - ord('A')
        #     freq_map[s_pos] += 1

        #     valid = (r - l + 1) - max(freq_map) <= k

        #     if valid:
        #         max_len = max(r - l + 1, max_len)
        #         continue
        #     else:
        #         freq_map[ord(s[l]) - ord('A')] -= 1
        #         l += 1
        
        # return max_len

        counts = {}
        max_len = 0

        l = 0
        max_freq = 0
        
        for r in range(len(s)):
            counts[s[r]] = 1 + counts.get(s[r], 0)
            max_freq = max(max_freq, counts[s[r]])

            while (r - l + 1) - max_freq > k:
                counts[s[l]] -= 1
                l += 1
            
            max_len = max(max_len, r - l + 1)
        
        return max_len