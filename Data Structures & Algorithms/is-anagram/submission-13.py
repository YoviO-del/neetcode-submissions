from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letterHashOne = defaultdict(int)
        letterHashTwo = defaultdict(int)

        # loop through both words
        # to add the chars
        for char in s:
            letterHashOne[char] += 1

        for char in t:
            letterHashTwo[char] += 1
        
        for key in letterHashOne.keys():
            if letterHashOne[key] != letterHashTwo[key]:
                return False 

        return True
