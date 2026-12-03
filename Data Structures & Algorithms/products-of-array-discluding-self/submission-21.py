class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = [1] * n

        lProd = 1
        for i in range(n):
            arr[i] *= lProd
            lProd *= nums[i]
        
        rProd = 1
        for i in reversed(range(n)):
            arr[i] *= rProd
            rProd *= nums[i]
        
        return arr


        