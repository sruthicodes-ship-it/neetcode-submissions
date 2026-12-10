class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        output = [0] * (2*len(nums))
        n = len(nums)
        count = 0
        for i in nums:
            output[count] = output[n+count] = i
            count += 1
        return output