class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # appsMap = {}
        # for i in range(len(s)):
        #     if s[i] in appsMap:
        #         appsMap[s[i]][1] = i
        #     else:
        #         appsMap[s[i]] = [i, i]
        
        # intervals = sorted(appsMap.values())
        # res = []
        # for interval in intervals:
        #     if res:
        #         if interval[0] <= res[-1][1]:
        #             res[-1][1] = max(res[-1][1], interval[1])
        #             continue
        #     res.append(interval)
            
        # return [r[1] - r[0] + 1 for r in res]

        appsMap = {}
        start = maxPos = 0
        res = []
        for i in range(len(s)):
            if s[i] in appsMap:
                appsMap[s[i]] = i
            else:
                appsMap[s[i]] = i
            
        for i in range(len(s)):
            maxPos = max(maxPos, appsMap[s[i]])
            if i == maxPos:
                res.append(maxPos - start + 1)
                maxPos = start = i + 1
        
        return res
