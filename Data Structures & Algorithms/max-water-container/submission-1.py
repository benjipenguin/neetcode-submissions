class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        result = 0 
        while left < right:
            area = (right - left) * min(heights[left], heights[right]) #right - left because the value of right is greater than left, we dont want a negative value to be returned
            result = max(result, area)
            if heights[left] < heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -= 1
            else:
                left += 1

        return result