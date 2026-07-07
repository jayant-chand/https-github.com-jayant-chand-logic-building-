class Solution:
    def sumAndMultiply(self, n: int) -> int:
        # Convert to string and filter out the '0's
        digits = [int(d) for d in str(n) if d != '0']
        
        if not digits:
            return 0
            
        # Concatenate and multiply
        x = int("".join(map(str, digits)))
        digit_sum = sum(digits)
        
        return x * digit_sum
