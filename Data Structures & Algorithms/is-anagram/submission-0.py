class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        counts,countt={},{}
        for ch in s:
            counts[ch]=counts.get(ch,0)+1
        for ch in t:
            countt[ch]=countt.get(ch,0)+1
        for ch in counts:
            if counts[ch]!=countt.get(ch,0):
                return False
        return True
        