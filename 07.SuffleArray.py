#input = [4,7,3,5,2,6,8,1]     n = 4
#output = [4,2,7,6,3,8,5,1]

def shuffle(nums,n):
    result = []
    for i in range(n):
        result.append(nums[i])
        result.append(nums[i+n])  
    return result
nums = [4,7,3,5,2,6,8,1]
n = (len(nums)//2) 
print(shuffle(nums,n))


# using while loop

def shuffle_array(nums, n):
    l= 1
    r = n
    while r < len(nums):
        temp = nums.pop(r)
        nums.insert(l,temp)
        l+=2
        r+=1
    return nums
nums = [4,7,3,5,2,6,8,1]
n = (len(nums)//2) 
print(shuffle_array(nums,n))







