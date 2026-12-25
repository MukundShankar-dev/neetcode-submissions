class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0

        longest_length = 1
        start = 0
        set_of_chars = set()

        for i in range(len(s)):
            if s[i] in set_of_chars:
                while s[start] != s[i]:
                    set_of_chars.remove(s[start])
                    start += 1
                start += 1
                longest_length = max(longest_length, i - start + 1)
            else:
                set_of_chars.add(s[i])
                longest_length = max(longest_length, i - start + 1)
            
        return longest_length
