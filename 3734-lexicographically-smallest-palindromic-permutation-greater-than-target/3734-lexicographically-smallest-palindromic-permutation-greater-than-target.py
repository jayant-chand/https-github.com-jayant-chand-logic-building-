class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        n = len(s)
        half_len = n // 2
        
        # 1. Frequency Map & Odd Character Verification
        counts = [0] * 26
        for ch in s:
            counts[ord(ch) - ord('a')] += 1
            
        odd_char = ""
        odd_count = 0
        for i in range(26):
            if counts[i] % 2 == 1:
                odd_count += 1
                odd_char = chr(ord('a') + i)
                
        # A palindrome can have at most one odd-frequency character
        if odd_count > 1:
            return ""

        # Adjust counts to hold only what's available for the first half
        half_counts = [cnt // 2 for cnt in counts]
        
        # Helper to construct the remaining portion of the first half greedily
        def build_greedy_tail(rem_counts):
            left = []
            for i in range(26):
                if rem_counts[i] > 0:
                    left.append(chr(ord('a') + i) * rem_counts[i])
            return "".join(left)

        best_res = None

        # 2. Backtracking / DFS Strategy
        def dfs(idx, current_prefix):
            nonlocal best_res
            
            # Base Case: Successfully matched target up to half_len
            if idx == half_len:
                mid_str = odd_char if n % 2 == 1 else ""
                full_palindrome = current_prefix + mid_str + current_prefix[::-1]
                if full_palindrome > target:
                    best_res = full_palindrome
                    return True
                return False

            target_ch_idx = ord(target[idx]) - ord('a')

            # Option A: Stay identical to the target prefix at this index
            if half_counts[target_ch_idx] > 0:
                half_counts[target_ch_idx] -= 1
                if dfs(idx + 1, current_prefix + target[idx]):
                    return True
                half_counts[target_ch_idx] += 1 # Backtrack

            # Option B: Deviate and pick a strictly larger character to safely beat target
            for next_idx in range(target_ch_idx + 1, 26):
                if half_counts[next_idx] > 0:
                    half_counts[next_idx] -= 1
                    greedy_tail = build_greedy_tail(half_counts)
                    half_counts[next_idx] += 1 # Restore
                    
                    # Construct the full palindrome properly
                    first_half = current_prefix + chr(ord('a') + next_idx) + greedy_tail
                    mid_str = odd_char if n % 2 == 1 else ""
                    best_res = first_half + mid_str + first_half[::-1]
                    return True
            
            return False

        dfs(0, "")
        return best_res if best_res else ""
