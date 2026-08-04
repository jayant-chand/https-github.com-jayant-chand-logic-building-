class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        nums.sort()
        miss = []

        for num in range(nums[0],nums[-1]):
            if num not in nums:
                miss.append(num)

        return miss



        