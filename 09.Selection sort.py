# input = [5 7 8 4 1 6 9 2]
# output = [1 2 4 5 6 7 8 9]

def selection_sort(nums):
    n = len(nums)
    for i in range(0,n):
        min_index = i
        for j in range(i+1,n):
            if nums[j]< nums[min_index]:
                min_index = j
        nums[i],nums[min_index] = nums[min_index],nums[i]
    return nums
nums = [5,7,8,4,1,6,9,2]
print(selection_sort(nums))