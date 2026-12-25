class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for s in strs:
            srt = ''.join(sorted(s))
            # print(f"srt: {srt}")
            if srt in groups:
                groups[srt].append(s)
            else:
                groups[srt] = [s]
            
        return [groups[i] for i in groups]