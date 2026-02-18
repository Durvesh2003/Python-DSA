# Remove Duplicate from sorted array
"""
nums = [1,1,1,2,3,4,4,7,9,9,9,10]
new = set(nums)
count=0
for i in new:
    count+=1
print(count)
"""

# Brute Solution
def array(nums):
    n = len(nums)
    freq_maps = {}
    for i in range(0,n):
        freq_maps[nums[i]]=0
    j= 0
    for k in freq_maps:
        nums[j] = k
        j +=1
    return j
nums = [1,1,1,2,3,4,4,7,9,9,9,10]
print(array(nums))

#Tc = O(2N) = O(N)
#Sc = O(N)

#Optimal Solution
def array(nums):
    n = len(nums)
    if n == 1:
        return 1
    i = 0
    j = i+1
    while j<n:
        if nums[j] != nums[i]:
            i+=1
            nums[i],nums[j] = nums[j],nums[i]
        j+=1
    return i+1
nums = [1,1,1,2,3,4,4,7,9,9,9,10]
print(array(nums))

#TC = O(n)
# SC = O(1)