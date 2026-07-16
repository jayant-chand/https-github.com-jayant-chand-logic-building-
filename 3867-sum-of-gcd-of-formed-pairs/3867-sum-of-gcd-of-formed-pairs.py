import math

class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        prefix_gcd = []
        current_max = 0
        
        # 1. Construct the prefix GCD array
        for x in nums:
            current_max = max(current_max, x)
            prefix_gcd.append(math.gcd(current_max, x))
            
        # 2. Sort the array to align smallest and largest values
        prefix_gcd.sort()
        
        ans = 0
        left, right = 0, len(prefix_gcd) - 1
        
        # 3. Use two pointers to pair elements and sum their GCDs
        while left < right:
            ans += math.gcd(prefix_gcd[left], prefix_gcd[right])
            left += 1
            right -= 1
            
        return ans
