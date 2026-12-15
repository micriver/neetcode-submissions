# [2, 7, 11, 15] with target = 9
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numIndexes = {}

        for i, num in enumerate(nums):
            diff  = target - num # 2

            # {2: 0}
            if diff not in numIndexes:
                numIndexes[num] = i
            else:
                return [numIndexes[diff], i]