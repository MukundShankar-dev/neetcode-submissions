class Solution:
    def isPalindrome(self, s: str) -> bool:
        p = ''.join(filter(str.isalnum, s))
        p = p.lower()
        print(f"length: {len(p)}")
        print(p)

        # if (len(p) % 2) == 0:
        #     print("fail because of length")
        #     return False

        l, r = 0, len(p) - 1
        
        while l <= r:
            if p[l] != p[r]:
                print(f"return because p[{l}] {p[l]} != p[{r}] {p[r]}")
                return False
            l += 1
            r -= 1
        
        return True
