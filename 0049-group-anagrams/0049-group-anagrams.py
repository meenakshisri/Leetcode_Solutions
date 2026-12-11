from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        #hashmap:[key:List]
        map = defaultdict(list)

        for s in strs:

            freq = [0] * 26

            for ch in s:
                freq[ord(ch)-ord('a')] += 1
            
            key = tuple(freq)

            map[key].append(s)

        return list(map.values())
        