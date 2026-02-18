def sorted_array(nums):
    n = len(nums)
    for i in range(0,n-1):
        if nums[i]>nums[i+1]:
            return False
    return True
# nums = [1,4,3,2,5,8,7,9]
nums = [1,2,3,4,7,9]
print(sorted_array(nums))