class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        n = len(s1)
        freq = self.createFreqMap(s1)
        
        l, r = 0, n

        while r <= len(s2):
            substr = s2[l:r]
            freqMap = self.createFreqMap(substr)

            if freqMap == freq:
                return True
            l +=1
            r += 1
        
        return False
    
    def createFreqMap(self, s):
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        
        return freq

        