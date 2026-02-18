# Find the sum of maximum subarray from the given array
# [-2,1,-3,4,-1,2,1,-5,4]

def Max_Sub_array(nums):
    maxi = float("-inf")
    for i in range(0,n):
        total = 0
        
        for j in range (i,n):
            total = total + nums[j]
            maxi = max(maxi,total)
    return maxi

nums = [-2,1,-3,4,-1,2,1,-5,4]
n = len(nums)

print(Max_Sub_array(nums))