# max_difference(nums: List[int]) -> int that takes a list of integers and
# returns the maximum difference between any two adjacent elements in the list,
# by subtracting the element on the right from the element on the left.
# In other words, it should return the maximum value of nums[i] - nums[i - 1] for all valid indices i.
# Example: Given the list [10, 1, 3, 7], the maximum adjacent difference is 7 - 3 = 4.
from typing import List


def max_difference(nums: List[int]) -> int:
    output = 0
    for i in range(len(nums) - 1):
        output = max(output, nums[i + 1] - nums[i])
    return output


print(max_difference([1, 2, 3, 4, 5, 6, 7, 8, 9]))
print(max_difference([1, 2, 3, 4, 5, 6, 8, 9]))
print(max_difference([10, 1, 3, 7]))
