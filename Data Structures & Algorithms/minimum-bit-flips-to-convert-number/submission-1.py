class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        goal ^= start

        count = 0

        while goal > 0:
            is_odd = goal & 1

            if is_odd:
                count += 1
            
            goal >>= 1
        
        return count
