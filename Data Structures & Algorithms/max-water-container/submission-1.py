class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, h = 0, len(heights) - 1
        vol_max = 0

        while l < h:
            a = heights[l]
            b = heights[h]
            volume = min(a, b) * (h - l)
            vol_max = max(volume, vol_max)           

            if heights[l] < heights[h]:
                l += 1
                while heights[l] < a:
                    l += 1
            else:
                h -= 1
                while heights[h] < b:
                    h -= 1
        return vol_max
        
            