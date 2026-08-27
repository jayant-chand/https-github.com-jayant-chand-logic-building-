from collections import Counter

class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        n = len(s)
        counts = Counter(s)
        
        # Track the prefix characters chosen so far
        prefix = []
        
        def backtrack(i: int) -> bool:
            # Base Case: If we matched the prefix up to the end of the string,
            # it means we created a permutation exactly equal to target.
            # But we need strictly GREATER than target.
            if i == n:
                return False
            
            char_t = target[i]
            
            # Scenario 1: Try to match target[i] exactly to continue building a matching prefix
            if counts[char_t] > 0:
                counts[char_t] -= 1
                prefix.append(char_t)
                
                if backtrack(i + 1):
                    return True
                
                # Backtrack if matching exactly didn't produce a valid greater permutation
                prefix.pop()
                counts[char_t] += 1
                
            # Scenario 2: Find the smallest available character strictly greater than target[i]
            # Since we iterate from ord(char_t)+1 up to ord('z'), the first one we find 
            # guarantees the smallest possible lexicographical suffix.
            for ascii_val in range(ord(char_t) + 1, ord('z') + 1):
                nxt_char = chr(ascii_val)
                if counts[nxt_char] > 0:
                    prefix.append(nxt_char)
                    counts[nxt_char] -= 1
                    
                    # Once a strictly greater character is safely placed, the remaining 
                    # characters can just be appended in sorted (ascending) order.
                    for ascii_rem in range(ord('a'), ord('z') + 1):
                        rem_char = chr(ascii_rem)
                        if counts[rem_char] > 0:
                            prefix.extend([rem_char] * counts[rem_char])
                    
                    return True
            
            return False

        if backtrack(0):
            return "".join(prefix)
        return ""
