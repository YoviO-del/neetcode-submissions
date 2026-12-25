from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        matchHash = defaultdict(list)

        for word in strs:
            alpha = [0] * 26

            for char in word:
                alpha[ord(char) - ord("a")] += 1

            matchHash[tuple(alpha)].append(word)


        return list(matchHash.values())
