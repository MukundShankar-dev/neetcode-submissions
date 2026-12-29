class Solution:

    def encode(self, strs: List[str]) -> str:
        # delimiter = "#%#"
        res = ""
        for s in strs:
            delimiter = f"{len(s)}#"
            res += delimiter + s
        return res

    def decode(self, s: str) -> List[str]:
        lptr = 0
        res = []
        while lptr < len(s):
            rptr = s.find('#', lptr)
            length = int(s[lptr:rptr])
            chunk = s[rptr+1 : rptr+1+length]
            res.append(chunk)
            lptr = rptr+1+length
        return res
