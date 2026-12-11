class Solution:
    def findMin(self, nums: List[int]) -> int:
        low = 0 
        high = len(nums) - 1
        result = nums[0]

        while low <= high:
            if nums[low] < nums[high]:
                result = min(result, nums[low]) #in case of a sorted ascending array where ofc the low is less than high

            mid = (low + high)//2
            result = min(result, nums[mid]) #usually for our mini subarray
            
            if nums[mid] >= nums[low]:
                low = mid + 1 #go thru the left side of the mid value 
            else:
                high = mid - 1 #go thru the right side of the mid value

        return result 
            
                