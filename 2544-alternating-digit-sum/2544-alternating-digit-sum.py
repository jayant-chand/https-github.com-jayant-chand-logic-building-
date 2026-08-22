class Solution:
    def alternateDigitSum(self, n: int) -> int:

        nums = list(map(int, str(n)))
        temp = []

        for i in range(len(nums)):
            if i % 2 == 0:
                temp.append(nums[i])
            else:
                temp.append(nums[i]*-1)
        
        return(sum(temp))
        



#take input number as n
#segeregate the digit by n % 10 
#assign 1st number as +ve ,2nd as negative and continue like this..: loop needed while n > 0, and reduce the numbe using n//10
# find the sum byt adding each digit
#main things is how to assign one time +ve one time neg: but mainly we have the number is positive ..only we need to assing the aterntive number as -ve