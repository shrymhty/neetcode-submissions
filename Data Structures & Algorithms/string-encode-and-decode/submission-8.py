class Solution:
    
    def encode(self, strs: List[str]) -> str:
        res = ""
        n = len(strs)
        for s in strs:
            res += str(len(s)) + '-'
            res += s
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        num = 0
        i = 0
        while i < len(s):
            num = 0
            while s[i] != '-':
                num = num * 10 + int(s[i])
                i += 1
            i += 1

            res.append(s[i:i+num])
            i += num
        return res        