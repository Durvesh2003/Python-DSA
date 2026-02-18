# find the second largest element  of an array
# nums = [55,32,97,-55,45,32,88,21]

# Direct Method (Brute force Solution)
def array(nums):
    nums.sort()
    # return nums[-2]  
           # or 
    n= len(nums)
    return nums[n-2]
nums= [55,32,97,-55,45,32,88,21]
print(array(nums))

# TC = O(NlogN)
# SC = O(1)


# metod 2 (Better solution)
def array(nums):
    largest = float("-inf")
    Second_Largest = float("-inf")
    n = len(nums)
    for i in range(0,n):
        largest = max(largest,nums[i])
    for i in range(0,n):
        if nums[i]>Second_Largest and nums[i] != largest:
            Second_Largest = nums[i]
    return Second_Largest
nums= [55,32,97,-55,45,82,32,88,21]
print(array(nums))

#TC = O(2N) = O(N)
#SC = O(1)

# Method 3 (Optimal Solution)
def array(nums):
    largest = float("-inf")
    Second_Largest = float("-inf")
    n = len(nums)
    for i in range(0,n):
        if nums[i]> largest:
            Second_Largest = largest
            largest = nums[i]
        if nums[i]>Second_Largest and nums[i] != largest:
            Second_Largest = nums[i]

    return Second_Largest
nums= [55,32,97,-55,45,32,88,21]
print(array(nums))

# TC = O(N)
# SC = O(1)