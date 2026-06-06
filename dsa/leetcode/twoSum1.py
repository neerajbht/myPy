from typing import List


class TwoSum:
    """
    Assumption that nums is sorted array of integers
    """

    def twoSum(nums: List[int], target: int) -> bool:
        left = 0
        right = len(nums) - 1
        while left < right:
            if nums[left] + nums[right] == target:
                return True
            elif target - nums[right] > nums[left]:
                ## target big
                right -= 1
            else:
                left -= 1
        return False
