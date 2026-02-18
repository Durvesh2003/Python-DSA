# Right rotate an array by 1 place

#Using Poping and insert
nums = [5,-2,3,9,0,6,10,7]
temp =nums.pop(-1)
nums.insert(0,temp)
print(nums)

# Using Slicing
nums = [5,-2,3,9,0,6,10,7]
n = len(nums)
# nums[:] = nums[-1:] + nums[0:n-1]
    #or
nums[:]= nums[n-1:] + nums[0:n-1]
print(nums)

# Third Method and Best method
def Rotate(nums):
    n = len(nums)
    temp = nums[n-1]
    for i in range(n-2,-1,-1):
        nums[i+1] = nums[i]
    nums[0] = temp
    return nums
nums = [5,-2,3,9,0,6,10,7]
print(Rotate(nums))

# TC = O(N-1)
# SC = O(1)

