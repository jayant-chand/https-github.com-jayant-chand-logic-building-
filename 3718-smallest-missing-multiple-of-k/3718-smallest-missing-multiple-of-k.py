class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        i = 1
        while k > 0:
            if k*i in nums:
                pass
                i +=1
            else:
                return k*i
                break




#we have to check for the least divisible number not present in list
#so for that what we can do is, we can check every multiple of that number 
#if number exist pass , if not return that number 

#for checking the multiple we need iternation.. when i > 0, k*i is in list
        