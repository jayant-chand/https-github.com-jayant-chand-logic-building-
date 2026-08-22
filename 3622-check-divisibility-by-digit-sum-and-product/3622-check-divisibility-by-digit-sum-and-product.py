class Solution:
    def checkDivisibility(self, n: int) -> bool:
        temp = n
        add = 0 
        prod = 1

        while temp > 0:
            digit = temp % 10 

            add = add + digit
            prod = prod * digit

            temp = temp // 10

        return n % (add + prod) == 0

        








#pass n
#make it in list
#check if n / (digit sum + digit product) 