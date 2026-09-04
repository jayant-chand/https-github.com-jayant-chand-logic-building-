class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        if n == 0:
            return -1
            
        # Step 1: Precompute the suffix minimums
        right = [0] * n
        curr_min = float('inf')
        for i in range(n - 1, -1, -1):
            if nums[i] < curr_min:
                curr_min = nums[i]
            right[i] = curr_min
            
        # Step 2: Iterate forwards to track prefix maximum and find the first stable index
        curr_max = float('-inf')
        for i in range(n):
            if nums[i] > curr_max:
                curr_max = nums[i]
            
            # Check the stability condition
            if curr_max - right[i] <= k:
                return i
                
        return -1
