class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for offset in range(31, -1, -1):
            if n % 2 != 0:
                res += 1 << offset
            n >>= 1
        
        return res