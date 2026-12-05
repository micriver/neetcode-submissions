class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums = [3,4,5,6] target = 7

        prevMap = {} # val: index

        # we need the index and hte number
        for i, num in enumerate(nums):
            diff = target - num

            if diff in prevMap:
                return [prevMap[diff], i]

            prevMap[num] = i

            """
            3:0
            4:1
            5:2
            6:3
            """
            
            