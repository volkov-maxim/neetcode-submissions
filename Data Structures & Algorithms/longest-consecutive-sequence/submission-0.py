import heapq

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) in [0, 1]: return len(nums)
        heapq.heapify(nums) # O(N)
        prev_min_num = heapq.heappop(nums) # O(logN)
        prev_longest = 0
        curr_longest = 1
        while nums:
            curr_min_num = heapq.heappop(nums) # O(logN)
            # print("prev_min_num", prev_min_num, "curr_min_num", curr_min_num, "prev_longest", prev_longest, "curr_longest", curr_longest)
            if prev_min_num + 1 == curr_min_num:
                curr_longest += 1
                prev_min_num = curr_min_num
            elif prev_min_num == curr_min_num:
                continue
            else:
                prev_longest = max(prev_longest, curr_longest)
                curr_longest = 1
                prev_min_num = curr_min_num
        
        return max(prev_longest, curr_longest)