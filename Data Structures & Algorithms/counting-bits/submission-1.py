class Solution:
    def countBits(self, n: int) -> List[int]:
        curr = [0]
        res = [0]
        for num in range(1, n + 1):
            if all(curr):
                curr = [1] + [0] * len(curr)
            else:
                for i in range(1, len(curr) + 1):
                    if not curr[-i]:
                        if -i == -1:
                            curr[-i:] = [1]    
                        else:
                            curr[-i:] = [1] + [0] * len(curr[-i+1:])
                        break

            res.append(sum(curr))
        
        return res