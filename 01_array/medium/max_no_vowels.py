class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        count = 0
        maxcount = 0
        vowels='aeiou'

        if len(s) == 1:
            if s in vowels:
                return 1
            else:
                return 0

        for vowel in s[:k]:
            if vowel in vowels:
                count += 1
        
        maxcount = count
        
        for i in range(k, len(s)):
            if s[i] in vowels:
                count += 1
            if s[i-k] in vowels:
                count -= 1

            maxcount = max(maxcount, count)
        
        return maxcount


        # l = 0
        # v = 0
        # mv = float('-inf')

        # vowels = ['a','e','i','o','u']

        # for r in range(len(s)):
        #     if s[r] in vowels:
        #         v += 1
        #     if r - l + 1 == k:
        #         mv = max(v,mv)
        #         if s[l] in vowels:
        #             v -= 1
        #         l += 1
            # if s[r] not in vowels:
            #     v -= 1 
        return mv