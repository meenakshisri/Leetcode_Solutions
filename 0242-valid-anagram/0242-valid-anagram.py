class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # adding Edge case
        if len(s) != len(t):
            return False

        freq = [0] * 26

        for ss, tt in zip(s,t):

            freq[ord(ss)-ord('a')] += 1
            freq[ord(tt)-ord('a')] -= 1

        for f in freq:
            if f!=0:
                return False
        return True
        