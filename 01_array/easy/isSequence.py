class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        i,j = 0,0

        while i < len(s) and j < len(t):
            if s[i] == t[j]:
                i += 1
            
            j += 1

        return True if len(s) == i else False


        # found = []
        # for i in range(len(t)):
        #     for j in  range(len(s)):
        #         if s[j] == t[i]:
        #             found.append(True)
        #         else:
        #             found.append(False)
        01_array/easy
        # return sum(found) == len(s)



        # d = dict()

        # for i in range(len(s)):
        #     d[s[i]] = False
        
        # for i in range(len(t)):
        #     if t[i] in d:
        #         d[t[i]] = True

        # return all(d)