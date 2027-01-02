class Solution:
    def climbStairs(self, n: int) -> int:
        # space optimized
        if n == 0 or n == 1:
            return n
        curr = 2
        prev = 1

        for i in range(3, n + 1):
            _sum = curr + prev

            prev = curr
            curr = _sum
        
        return curr
