class TimeMap:

    # Map --> array approach. Take advantage of the fact that timestamps are guaranteed to be in increasing order.
    def __init__(self):
        self.data = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data:
            self.data[key].append([value, timestamp])
        else:
            self.data[key] = [[value, timestamp]]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data:
            return ""
        
        vals = self.data[key]
        l = 0
        r = len(vals) - 1
        while l <= r:
            idx = (l + r) // 2
            if vals[idx][1] == timestamp:
                return vals[idx][0]
            elif vals[idx][1] < timestamp:
                l = idx + 1
            else:
                r = idx - 1
        if vals[r][1] < timestamp:
            return vals[r][0]
        else:
            return ""
        

    # Map --> map approach (binary sort on timestamps, which are keys of nested dicts)
    # def __init__(self):
    #     self.data = {}

    # def set(self, key: str, value: str, timestamp: int) -> None:
    #     if key in self.data:
    #         self.data[key][timestamp] = value
    #     else:
    #         self.data[key] = {timestamp: value}

    # def get(self, key: str, timestamp: int) -> str:
    #     if key not in self.data:
    #         return ""
    #     else:
    #         dct = self.data[key]
            
    #         if timestamp in dct:
    #             return dct[timestamp]

    #         sorted_keys = sorted(dct.keys())
            
    #         # now we need to search for the last stored timestamp < timestamp
    #         if sorted_keys[0] > timestamp:
    #             return ""

    #         l = 0
    #         r = len(sorted_keys) - 1

    #         while l <= r:
    #             idx = (l + r) // 2
    #             if sorted_keys[idx] < timestamp:
    #                 l = idx + 1
    #             elif sorted_keys[idx] > timestamp:
    #                 r = idx - 1
            
    #         if sorted_keys[r] < timestamp:
    #             return dct[sorted_keys[r]]
    #         else:
    #             return ""
