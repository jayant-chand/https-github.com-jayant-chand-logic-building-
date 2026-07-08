class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:
        MOD = 10**9 + 7
        n = len(s)
        
        # 1. Filter out all non-zero digits to form string t
        t = [ch for ch in s if ch != '0']
        len_t = len(t)
        
        # 2. Precompute prefix numerical values for string t
        pref_val = [0] * (len_t + 1)
        for i in range(len_t):
            pref_val[i + 1] = (pref_val[i] * 10 + int(t[i])) % MOD
            
        # Precompute powers of 10 for O(1) substring value retrieval
        pow10 = [1] * (len_t + 1)
        for i in range(1, len_t + 1):
            pow10[i] = (pow10[i - 1] * 10) % MOD
            
        # 3. Precompute prefix counts of non-zero digits and prefix sums of all digits
        non_zero_count = [0] * (n + 1)
        pref_sum = [0] * (n + 1)
        
        for i, ch in enumerate(s):
            val = int(ch)
            non_zero_count[i + 1] = non_zero_count[i] + (1 if val > 0 else 0)
            pref_sum[i + 1] = pref_sum[i] + val
            
        ans = []
        for l, r in queries:
            # Total sum of digits in the range [l, r]
            digit_sum = pref_sum[r + 1] - pref_sum[l]
            
            # Map the [l, r] range of s to the [L_t, R_t] range of t
            L_t = non_zero_count[l]
            R_t = non_zero_count[r + 1] - 1
            
            if L_t > R_t:
                # No non-zero digits found
                concat_val = 0
            else:
                # Compute numerical value of t[L_t...R_t] in O(1)
                concat_val = (pref_val[R_t + 1] - pref_val[L_t] * pow10[R_t - L_t + 1]) % MOD
                
            result = (concat_val * (digit_sum % MOD)) % MOD
            ans.append(result)
            
        return ans
