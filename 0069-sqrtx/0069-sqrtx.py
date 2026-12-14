class Solution:
    def mySqrt(self, x: int) -> int:

        l, r = 0, x

        while l<=r:
            mid = l+((r-l)//2)
            if mid*mid == x:
                return mid
            elif mid*mid < x:
                l = mid+1
            else:
                r = mid-1
        return r # return r because while condition will terminate when r<l. And we need to round of in this manner--> sqrt(8) = 2.82 = 2, not 3.So return the least pointer

        