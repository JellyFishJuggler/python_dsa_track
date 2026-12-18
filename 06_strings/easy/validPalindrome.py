class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = "".join(i for i in s if i.isalnum())
        s = s.lower().strip()
        d = s
        d = d[::-1]

        ans = all(i == j for i,j in zip(s,d))
        return ans   