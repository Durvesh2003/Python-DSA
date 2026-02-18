# Direct using max function
def array(nums):
    d1 = max(nums)
    return d1
nums=[52,32,-97,99,3,67]
print(array(nums))

# without using direct fubnction
def array(nums):
    largest = nums[0]
    n = len(nums)
    for i in range(0,n):
        # largest = max(largest,nums[i])
               #  OR  #
        if nums[i]> largest:
            largest = nums[i]
    return largest    
nums=[52,32,-97,99,3,67]
print(array(nums))

#TC = O(N)
#SC = O(2) = O(1)


# METHOD 2
def array(nums):
    largest = float("-inf")     # smallest value is defined as -infinity
    n= len(nums)
    for i in range(0,n):
        largest = max(largest,nums[i])
    return largest
nums=[52,32,-97,99,3,67]
print(array(nums))

