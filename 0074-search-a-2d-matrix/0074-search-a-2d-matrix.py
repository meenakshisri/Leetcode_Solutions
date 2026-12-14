class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        '''
        Approach:
        1. Find mid num
        2. compare with target
        3. compute new mid
        '''
        rows = len(matrix)
        cols = len(matrix[0])

        l = 0
        r = rows * cols - 1 #imp

        while l<=r:
            mid = l+((r-l)//2)

            nrow = mid // cols  #imp
            ncol = mid % cols  #imp

            num = matrix[nrow][ncol] #imp

            if num == target:
                return True
            elif num > target:
                r = mid-1
            else:
                l = mid+1
        return False

        