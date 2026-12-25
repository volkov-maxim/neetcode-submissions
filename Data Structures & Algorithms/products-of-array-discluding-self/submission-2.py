from collections import Counter

class Solution:
    def productCounter(self, num: int, counter: dict) -> int:
        res = 1
        for k, v in counter.items():
            if k == 1: continue
                
            if k == num: 
                if v == 1: continue
                else:
                    v -= 1
            
            res *= k * v
            if res == 0: return 0

        return res

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [None] * len(nums)
        counter = Counter(nums)
        products = dict()
        for i in range(len(nums)):
            try: 
                output[i] = products[nums[i]]
            except KeyError:
                products[nums[i]] = self.productCounter(nums[i], counter)
                output[i] = products[nums[i]]

        return output