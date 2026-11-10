class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        seen = {}

        for i , x in enumerate(numbers):
            needed = target - x

            if needed in seen:
                return(seen[needed]+1, i+1)
            
            seen[x] = i
