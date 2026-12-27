# Enhanced brute-force decision.

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums: return nums
        res = set()
        seen_pairs = set()
        seen_triplets = set()
        for i in range(len(nums) - 2):

            for j in range(i + 1, len(nums) - 1):
                pair = tuple(sorted([nums[i], nums[j]]))
                if pair in seen_pairs:
                    continue
                else:
                    seen_pairs.add(pair)

                for k in range(j + 1, len(nums)):
                    triplet = tuple(sorted([nums[i], nums[j], nums[k]]))
                    if triplet in seen_triplets:
                        continue
                    else:
                        seen_triplets.add(triplet)
                    
                        if not sum(triplet):
                            
                            if triplet in res:
                                continue
                            else:
                                res.add(triplet)
        
        return [list(r) for r in res]