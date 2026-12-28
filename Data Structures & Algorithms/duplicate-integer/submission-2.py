class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # brute force solutions O(n)
        has_seen = {};

        for i in nums:
            if i in has_seen:
                has_seen[i] += 1
            else:
                has_seen[i] = 1

        for v in has_seen.values():
            if v >= 2:
                return True
            
        return False

        # O(1)
        

        

      