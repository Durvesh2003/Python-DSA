# array= [2,3,0,5,2,0,1,0,3]
# output=[2,3,5,2,1,3,0,0,0]

def End_zero(nums,i,n):
    while i<=n:
        if nums[i] == 0:
            temp = nums.pop(i)
            nums.append(temp)
        i+=1
    return nums

nums = [2,3,0,5,2,0,1,0,3]
print(End_zero(nums,0,len(nums)-1))