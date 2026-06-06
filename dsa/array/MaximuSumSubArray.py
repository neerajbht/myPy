from typing import List


class MaximumSumSubArray:
    ## # Kadane's Algorithm: O(n)
    def sumSubArray(self, arr: List[int]) -> int:
        sum = 0
        maxSum = 0
        for num in arr:
            sum = max(sum, 0)
            sum += num
            maxSum = max(sum, maxSum)

        return sum

    # brut force
    def nonEmptySubArrayBrut(nums: List[int]) -> int:
        maxSum = nums[0]
        for i in range(len(nums)):
            curSum = 0
            for j in range(1, len(nums)):
                curSum + curSum + nums[j]
                maxSum = max(curSum + maxSum)
        return maxSum

    # sliding window to find maxL, maxR of the index position giving max Sum

    def maxSumSliding(nums: List[int]) -> List[int]:
        maxSum = 0
        curSum = 0
        L = 0
        maxL, maxR = 0, 0
        for R in range(len(nums)):
            if curSum < 0:
                curSum = 0
                L = R
            curSum += curSum + nums[R]
            if curSum > maxSum:
                maxSum = curSum
                maxL, maxR = L, R
        return [maxL, maxR]
