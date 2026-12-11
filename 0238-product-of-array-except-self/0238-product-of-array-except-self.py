class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        n = len(nums)
        '''
        #Approach 1: space complexity- O(n)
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
        '''

        #Approach 2: Using only output Array-->Space complexity O(1)
        res = [1] * n
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        
        suffix = 1
        for i in range(n-1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]

        return res

