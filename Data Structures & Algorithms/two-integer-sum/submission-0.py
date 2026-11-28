class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        count = {}
        ans = []
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in count:
                if count[diff] < i:
                    ans.extend([count[diff], i])
                    break
                ans.extend([i, count[diff]])
                break
            count[nums[i]] = i
        return ans