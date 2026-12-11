from typing import List

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        def binary_search(nums: List[int], target: int) -> bool:
            low = 0
            high = len(nums) - 1
          
            while low <= high:
                mid = (low + high) // 2
                if nums[mid] < target:
                    low = mid + 1
                elif nums[mid] > target:
                    high = mid - 1
                elif nums[mid] == target:
                    return True
            return False

        ROW = len(matrix)
        top = 0 
        bottom = ROW - 1
        target_row = -1

        while top <= bottom:
            row = (top + bottom) // 2
            if target < matrix[row][0]:
                bottom = row - 1
            elif target > matrix[row][-1]:
                top = row + 1
            else:
                target_row = row
                break

        # Step 2: If a valid row was found, binary search inside it
        if target_row != -1:
            return binary_search(matrix[target_row], target)
        
        return False


