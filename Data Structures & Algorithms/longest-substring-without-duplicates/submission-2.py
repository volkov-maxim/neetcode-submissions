class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        sub = deque()
        for i in range(len(s)):
            if s[i] in sub:
                res = max(res, len(sub))
                while sub.popleft() != s[i]:
                    ...
                sub.append(s[i])
            else:
                sub.append(s[i])
        
        return max(res, len(sub))