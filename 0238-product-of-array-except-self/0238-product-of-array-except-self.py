class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        #Approach 1: space complexity- O(n)
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n

        for i in range(1, n):
            prefix[i] = prefix[i-1] * nums[i-1]
        
        for i in range(n-2, -1, -1):
            postfix[i] = postfix[i+1] * nums[i+1]

        #Output array
        res = [1] * n

        for i in range(n):
            res[i] = prefix[i] * postfix[i]

        return res
        