class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums: return nums
        res = set()
        for i in range(len(nums) - 2):

            for j in range(i + 1, len(nums) - 1):

                for k in range(j + 1, len(nums)):
                    
                    if not (nums[i] + nums[j] + nums[k]):
                        
                        threesome = tuple(sorted([nums[i], nums[j], nums[k]]))
                        if threesome in res:
                            continue
                        else:
                            res.add(threesome)
        
        return [list(r) for r in res]