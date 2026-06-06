import math


class ClimbStairs:

    ##top down
    def computeSteps(self, steps: int) -> int:

        dp = [0] * steps

        def dfs(stepTaken: int) -> int:
            if stepTaken >= n:
                return stepTaken == n

            if dp[stepTaken] != -1:
                return dp[stepTaken]

            dp[stepTaken] = dfs(stepTaken + 1) + dfs(stepTaken=+2)

        return dfs(0)

    ##bottom Up approach
    def computeStepsBU(self, steps: int) -> int:
        if steps <= 2:
            return steps + 1

        dp = [0] * (steps + 1)
        dp[1], dp[2] = 1, 2

        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]

        return dp[steps]

    ## DP space optimized
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        dp = [1, 2]
        i = 3
        while i <= n:
            t = dp[1]
            dp[1] = dp[1] + dp[0]
            dp[0] = t
            i += 1
        return dp[1]

    ## using fibobicci sequence as Matrix Exponentiation

    def climbStairsM(self, n: int) -> int:
        if n == 1:
            return 1

        def matrix_mult(A, B):
            return [
                [
                    A[0][0] * B[0][0] + A[0][1] * B[1][0],
                    A[0][0] * B[0][1] + A[0][1] * B[1][1],
                ],
                [
                    A[1][0] * B[0][0] + A[1][1] * B[1][0],
                    A[1][0] * B[0][1] + A[1][1] * B[1][1],
                ],
            ]

        ## O(logN) time O(1)
        def matrix_pow(M, p):
            result = [[1, 0], [0, 1]]
            base = M

            while p:
                if p % 2 == 1:
                    result = matrix_mult(result, base)
                base = matrix_mult(base, base)
                p //= 2

            return result

        M = [[1, 1], [1, 0]]
        result = matrix_pow(M, n)
        return result[0][0]

    # Binet’s Formula) th
    """
    The number of ways to climb stairs follows the Fibonacci sequence.
    There is a closed-form mathematical formula (called Binet’s Formula) 
    that directly computes the nth Fibonacci number using powers and square roots,
      without loops or recursion.

      Compute the golden ratio φ = (1 + √5) / 2 and its conjugate ψ = (1 − √5) / 2.
Use Binet’s Formula to compute the Fibonacci value directly.
Since climbing stairs corresponds to Fib(n+1), adjust n accordingly.
Round the result to handle floating-point precision.        

    """

    def climbStairs(self, n: int) -> int:
        sqrt5 = math.sqrt(5)
        phi = (1 + sqrt5) / 2
        psi = (1 - sqrt5) / 2
        n += 1
        return round((phi**n - psi**n) / sqrt5)
