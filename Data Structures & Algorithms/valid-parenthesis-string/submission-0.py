class Solution:
    def checkValidString(self, s: str) -> bool:
        to_close = [0, 0]
        # to_open = 0
        # jokers = 0
        
        for c in s:
            if c == '(':
                to_close[0] += 1
                to_close[1] += 1
            if c == ')':
                to_close[0] = max(0, to_close[0] - 1)
                to_close[1] -= 1
            if c == '*':
                to_close[0] = max(0, to_close[0] - 1)
                to_close[1] += 1
            
            if to_close[1] < 0:
                return False
            

        return to_close[0] == 0