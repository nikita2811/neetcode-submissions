class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_dict = {}
        t_dict = {}

        for st in range(0,len(s)):
            if s[st] in s_dict:
                s_dict[s[st]] +=1
            else:
                s_dict[s[st]] = 1
            

        for tt in range(0,len(t)):
            if t[tt] in t_dict:
                t_dict[t[tt]] +=1
            else:
                t_dict[t[tt]] = 1
        if s_dict == t_dict:
            return True
        return False
        