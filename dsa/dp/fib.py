from typing import List


class Fib:

    def computeFib(self, n: int, cache: List[int]) -> int:
        if n <= 1:
            return n
        if cache[n] != 0:
            return cache[n]
        cache[n] = self.computeFib(n - 1, cache) + self.computeFib(n - 2, cache)
        return cache[n]

    def memoization(self, n, cache) -> int:
        if n <= 1:
            return n
        if n in cache:
            return cache[n]

        cache[n] = self.memoization(n - 1, cache) + self.memoization(n - 2, cache)
        return cache[n]

    def dp(self, n: int) -> int:
        if n < 2:
            return n
        dp = [0, 1]
        i = 2
        while i <= n:
            temp = dp[1]
            dp[1] = dp[1] + dp[0]
            dp[0] = temp
            i += 1

        return dp[1]


n = 6
cache = [0] * (n + 1)


fb = Fib()

print(f" fib memoization {fb.computeFib(n,cache)}")

print(f" fib dp {fb.dp(n)}")
