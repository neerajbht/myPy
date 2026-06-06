class MinEatingSpeed:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        l, r = 1, max(piles)  ## max of piles
        res = r

        while l < r:
            k = (l + r) // 2
            totalTime = 0
            ## compute time
            for b in piles:
                totalTime += math.ceil(float(b) / k)

                if totalTime <= h:
                    res = k
                    r = k - 1
                else:
                    l = K + 1
        return res
