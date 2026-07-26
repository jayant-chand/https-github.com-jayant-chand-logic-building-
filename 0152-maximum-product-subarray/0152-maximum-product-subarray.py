class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Initialize max, min, and result with the first element
        cur_max = nums[0]
        cur_min = nums[0]
        max_prod = nums[0]
        
        # Iterate through the rest of the array
        for num in nums[1:]:
            # If the current number is negative, cur_max and cur_min swap roles
            if num < 0:
                cur_max, cur_min = cur_min, cur_max
            
            # Update cur_max and cur_min
            cur_max = max(num, cur_max * num)
            cur_min = min(num, cur_min * num)
            
            # Keep track of the overall maximum product
            max_prod = max(max_prod, cur_max)
            
        return max_prod