class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        output = [-1] * n
        max_value = arr[n-1]

        for i in range(n-2, -1, -1):
            print("i value is: ", i)
            output[i] = max_value
            max_value = max(max_value, arr[i])
            
        
        return output

