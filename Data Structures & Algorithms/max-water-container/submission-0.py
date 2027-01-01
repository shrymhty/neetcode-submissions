class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, h = 0, len(heights) - 1
        vol_max = 0

        while l < h:
            volume = min(heights[l], heights[h]) * (h - l)
            vol_max = max(volume, vol_max)           

            if heights[l] < heights[h]:
                l += 1
            elif heights[h] < heights[l]:
                h -= 1
            else:
                l += 1
                h -= 1
        return vol_max
        
            