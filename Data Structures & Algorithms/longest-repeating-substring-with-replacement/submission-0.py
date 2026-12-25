class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Brute force approach:
        freq_map = [0] * 26
        max_len = 0
        l = 0
        
        for r in range(len(s)):
            s_pos = ord(s[r]) - ord('A')
            freq_map[s_pos] += 1

            valid = (r - l + 1) - max(freq_map) <= k

            if valid:
                max_len = max(r - l + 1, max_len)
                continue
            else:
                freq_map[ord(s[l]) - ord('A')] -= 1
                l += 1
            max_len = max(r - l + 1, max_len)
        
        return max_len
