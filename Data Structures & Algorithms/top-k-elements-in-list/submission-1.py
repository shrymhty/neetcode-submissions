class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqMap = {}
        res = []
        if len(nums) < 2:
            return nums
        
        for num in nums:
            freqMap[num] = freqMap.get(num, 0) + 1
        
        sorted_map = sorted(freqMap.items(), key=lambda item: item[1], reverse=True)

        for key, v in sorted_map:
            if len(res) == k:
                break
            res.append(key)
        
        return res