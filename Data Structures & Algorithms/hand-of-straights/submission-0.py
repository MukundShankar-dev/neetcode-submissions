class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize > 0:
            return False

        mp = Counter(hand)
        sorted_keys = sorted(mp.keys())

        for key in sorted_keys:
            if mp[key] == 0:
                continue
            
            needed = mp[key]
            for i in range(key, key + groupSize):
                if i not in sorted_keys:
                    return False
                if mp[i] < needed:
                    return False
                mp[i] -= needed
            
        return True
        