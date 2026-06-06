from typing import List


class MaxProductExceptSelf:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_cnt = 1, 0
        for num in nums:
            if num:
                prod *= num
            else:
                zero_cnt += 1
        if zero_cnt > 1:
            return [0] * len(nums)

        res = [0] * len(nums)
        for i, c in enumerate(nums):
            if zero_cnt:
                res[i] = 0 if c else prod
            else:
                res[i] = prod // c
        return res

    def produdctPrefix(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        pre = [0] * n
        sufx = [0] * n
        pre[0], sufx[n - 1] = 1, 1

        for i in range(1, n):
            pre[i] = nums[i - 1] * pre[i - 1]

        print(pre)

        for i in range(n - 2, -1, -1):
            sufx[i] = nums[i + 1] * sufx[i + 1]

        print(sufx)
        for i in range(n):
            res[i] = pre[i] * sufx[i]
        return res


c = MaxProductExceptSelf()

res = c.productExceptSelf([1, 2, 4, 5, 1])
res2 = c.produdctPrefix([1, 2, 4, 5, 1])
# print(res)
print(res2)
