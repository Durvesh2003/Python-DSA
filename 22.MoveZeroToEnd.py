# Move Zero to end

#Brute Solution
def Move_to_end(nums):
    n= len(nums)
    temp =[]
    for i in range(0,n):
        if nums[i] != 0:
            temp.append(nums[i])
    
    n2 = len(temp)
    for i in range(0,n2):
        nums[i]=temp[i]
    for i in range(n2,n):
        nums[i] = 0
    return nums                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        
nums= [1,0,2,4,3,0,0,3,5,1]
print(Move_to_end(nums))

# TC = O(N+N) = O(N)
# Sc= O(N)

#optimal solution                                                                                                   
def Move_to_end(nums):
    n= len(nums)
    if n == 1:
        return
    i=0
    while i<n:
        if nums[i] == 0:
            break
        i+=1
    if i == n:                           # This condition is used when array given does not have zeros
        return                                                                                        
    j = i+1
    while j<n:
        if nums[j] != 0:
            nums[i],nums[j] = nums[j],nums[i]
            i+=1
        j+=1
    return nums                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               
nums= [1,0,2,4,3,0,0,3,5,1]
print(Move_to_end(nums))


# TC = O(N)
# SC = O(1)