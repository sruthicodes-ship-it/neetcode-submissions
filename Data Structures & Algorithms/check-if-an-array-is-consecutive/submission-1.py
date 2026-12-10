class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        smallest = min(nums)
        largest = smallest + len(nums) - 1
        numSet = set(nums)
        for i in range(smallest, largest + 1):
            if i not in numSet:
                return False
        return True