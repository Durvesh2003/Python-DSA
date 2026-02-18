# nums = [5,9,1,2,4,15,6,3]
# target = 13
# output = [1,4]

# Brute Force Solution               TC = O(n2)
def TwoSum(nums):
    for i in range(0,n-1):
        for j in range(i+1,n):
            if nums[i] + nums[j] == 13:
                return [i,j]
nums = [5,9,1,2,4,15,6,3]
n = len(nums)
print(TwoSum(nums))

# Optimal Solution              TC = O(n)     SC = O(n)
def Two_Sum(numss,target):
    hashmap = {}
    for i in range(0,n):
        remaining = target - numss[i]
        if remaining in hashmap:
            return [hashmap[remaining],i]
        hashmap[numss[i]] = i
numss = [5,9,1,2,4,15,6,3]
n = len(nums)
print(Two_Sum(nums,13))