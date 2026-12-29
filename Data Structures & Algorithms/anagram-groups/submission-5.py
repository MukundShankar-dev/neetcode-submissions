class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        
        for word in strs:
            word_map = {}
            for char in word:
                word_map[char] = word_map.get(char, 0) + 1
            word_map = tuple(sorted(word_map.items()))
            if word_map in anagrams:
                anagrams[word_map].append(word)
            else:
                anagrams[word_map] = [word]
        
        return list(anagrams.values())
