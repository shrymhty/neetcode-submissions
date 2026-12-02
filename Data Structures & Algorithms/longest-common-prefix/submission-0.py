class Solution:
    def commonPrefix(self, arr, l, r):
        if l == r:
            return arr[l]

        if l < r:
            mid = l + (r - l) // 2
            p1 = self.commonPrefix(arr, l, mid)
            p2 = self.commonPrefix(arr, mid+1, r)

        return self.commonPrefixCalc(p1, p2)
    
    def commonPrefixCalc(self, str1, str2):
        res = []
        n1, n2 = len(str1), len(str2)

        for i in range(min(n1, n2)):
            if str1[i] != str2[i]:
                break
            res.append(str1[i])
        
        return ''.join(res)
    
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        return self.commonPrefix(strs, 0, len(strs)-1)
