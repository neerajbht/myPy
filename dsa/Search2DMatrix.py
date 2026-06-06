class Search2DMatrix:
#You are given an m x n 2-D integer array matrix and an integer target.
#Each row in matrix is sorted in non-decreasing order.
#The first integer of every row is greater than the last integer of the previous row.
# ##

    def binary(self, data, target) -> int:

        l = 0
        r = len(data) - 1

        while l <= r:
            mid = l + (r - l) // 2
            if target == data[mid]:
                return mid
            elif target > data[mid]:
                l = mid + 1
            else:
                h = mid - 1

        return -1
    

    def searcMatric( self , data,target) -> int:
        



        
