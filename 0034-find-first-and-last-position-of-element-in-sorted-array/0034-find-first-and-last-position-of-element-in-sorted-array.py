class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        n = len(nums)

        left_most = self.leftmost(nums, target, n)
        right_most = self.rightmost(nums, target, n)

        return [left_most, right_most]

    def leftmost(self, nums, target, n):

        l, r = 0, n-1
        left_most = -1

        while l<=r:
            mid = l+((r-l)//2)

            if nums[mid] == target:
                left_most = mid #possibly leftmost
                r = mid-1
            elif nums[mid] > target:
                r = mid-1                
            else:
                l = mid+1
        return left_most

    def rightmost(self, nums, target, n):

        l, r = 0, n-1
        right_most = -1

        while l<=r:
            mid = l+((r-l)//2)

            if nums[mid] == target:
                right_most = mid
                l = mid+1
            elif nums[mid]<target:
                l = mid+1
            else:
                r = mid-1
        return right_most