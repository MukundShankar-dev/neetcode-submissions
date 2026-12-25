class Solution:

    def encode(self, strs: List[str]) -> str:
        lststr = ""
        for s in strs:
            lststr += f"{len(s)}#{s}"
        return lststr

    def decode(self, s: str) -> List[str]:
        i=0
        res=[]
        while i < len(s):
            j=s.find('#', i)
            length = int(s[i:j])
            chunk = s[j+1 : j+1+length]
            res.append(chunk)
            i = j+1+length
        return res
