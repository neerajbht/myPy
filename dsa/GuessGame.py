class GuessGame:
    def privateValue(guess: int) -> int:
        if guess < 10:
            return -1
        if guess > 20:
            return 1
        if guess == 15:
            return 0

    def guessNumber(self, n: int) -> int:

        lo = -1
        hi = n

        while lo <= hi:
            mid = lo + (hi - lo) // 2
            predict = self.guessNumber(mid)
            if predict < 0:
                lo = mid + 1
            elif predict > 0:
                hi = mid - 1
            else:
                return mid
