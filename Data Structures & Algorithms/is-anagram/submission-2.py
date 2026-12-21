class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        t_count = {}

        for ch in s:
            s_count[ch]  =s_count.get(ch,0) + 1

        for char in t:
            t_count[char] = t_count.get(char,0) +1

        return s_count == t_count