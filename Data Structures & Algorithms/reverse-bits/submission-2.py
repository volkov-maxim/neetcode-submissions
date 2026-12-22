class Solution:
    def reverseBits(self, n: int) -> int:
        l = list(f"{n:032b}")
        for i in range(16):
            l[i], l[31-i] = l[31-i], l[i]
        
        return int("".join(l), 2)