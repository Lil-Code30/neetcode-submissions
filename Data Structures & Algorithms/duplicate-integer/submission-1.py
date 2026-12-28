class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # brute force solutions
        has_seen = {};

        for i in nums:
            if i in has_seen:
                has_seen[i] += 1
            else:
                has_seen[i] = 1

        for k,v in has_seen.items():
            if v >= 2:
                return True
            
        return False

      