class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        left = [1] * n
        right = [1] * n

        for i in range(n):
            if i == 0:
                continue
            left[i] *= nums[i-1] * left[i-1]
        
        for i in range(n-1, -1, -1):
            if i == n-1:
                continue
            right[i] *= nums[i+1] * right[i+1]
        
        for i in range(n):
            res[i] = left[i] * right[i]

        return res    
