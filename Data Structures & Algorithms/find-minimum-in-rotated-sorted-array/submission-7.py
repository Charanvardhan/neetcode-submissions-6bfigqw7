class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        l = 0
        r = n - 1

        while l <= r:
            mid = (l+r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                if (mid - 1) == -1:
                    return nums[mid]
                if (mid - 1) >= 0:
                    if nums[mid] < nums[mid - 1]:
                        return nums[mid]
                    else:
                        r = mid - 1
        

                
        
            
        