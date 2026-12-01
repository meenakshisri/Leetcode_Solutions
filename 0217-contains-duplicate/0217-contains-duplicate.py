class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:

        vis = set()

        for n in nums:
            if n in vis:
                return True
            vis.add(n)
        
        return False

        