class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        idx = -1
        n = len(nums)

        if n == 1:
            return -1

        for i in range(n-2,-1,-1):
            if nums[i] < nums[i+1]:
                idx = i
                break
        if idx != -1:   
            for i in range(n-1,idx,-1):
                if nums[i] > nums[idx]:
                    nums[i],nums[idx] = nums[idx],nums[i]
                    break

        l, r = idx+1, n-1
        while l < r:
            nums[l],nums[r] = nums[r],nums[l]
            l += 1
            r -= 1
        
