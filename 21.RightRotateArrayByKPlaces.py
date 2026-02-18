# Right rotate array by kn  places

#Brute Solution
def Rotate(nums,k):
    n = len(nums)
    for i in range(0,k):
        temp = nums.pop()    # it will pop the last element
        nums.insert(0,temp)
    return nums
nums = [3,9,5,6,7,2]
k = 3                             #int(input("Enter tbhe number of rotation" ))
print(Rotate(nums,k))


#Using Slicing    #Better solution
def Rotate(nums,k):
    n= len(nums)
    k = k%n
    nums[:] = nums[n-k:] + nums[:n-k]
    return nums
nums = [3,9,5,6,7,2,10,9]
k = 3
print(Rotate(nums,k))

#Optimal solution
def reverse(nums,Left,Right):
    while Left<Right:
        nums[Left],nums[Right]= nums[Right],nums[Left]
        Left+=1
        Right-=1
    return nums
nums= [3,9,5,6,7,2,10,9]
n= len(nums)
k= 5
reverse(nums,n-k,n-1)
reverse(nums,0,n-k-1)
reverse(nums,0,n-1)
print(nums)