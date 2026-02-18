def Linear_search(nums, target):
    n = len(nums)
    for i in range(0,n):
        if nums[i] == target:
            return i
    return -1
nums = [10,20,25,10,10,-5,-3,-2,7]
target = 10
print(Linear_search(nums,target))