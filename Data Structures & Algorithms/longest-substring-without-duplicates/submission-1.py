class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        seen = set()
        maxLen = 0

        l, r = 0, 0

        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
            else:
                seen.remove(s[l])
                l += 1
                continue
            
            r += 1
            maxLen = max(maxLen, (r-l))
            
        return maxLen