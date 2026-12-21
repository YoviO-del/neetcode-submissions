from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        numsHash = defaultdict(int)

        for num in nums:
            numsHash[num] += 1

        for value in numsHash.values():
            if value > 1:
                return True
        
        return False