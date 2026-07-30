class Solution:
    def minimumPushes(self, word: str) -> int:
        b =len(word)
        c = 0
        for i in range(b):
            c += i//8 +1
        
        return c