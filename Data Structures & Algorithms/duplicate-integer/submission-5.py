class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        # brute force solutions O(n)
        has_seen = set();

        # for i in nums:
        #     if i in has_seen:
        #         has_seen[i] += 1
        #     else:
        #         has_seen[i] = 1

        # for v in has_seen.values():
        #     if v >= 2:
        #         return True
            
        # return False

        for num in nums:
            if num in has_seen:
                return True
            has_seen.add(num)
        return False

"""
The set version is still the better one here. It returns as soon as it finds a duplicate. In [1, 1, 2, 3, ..., 100000], it stops at the second element, while the dictionary version counts everything first. It's also shorter, and you only need to know whether a number appeared, not how many times.
"""
        
        

        

      