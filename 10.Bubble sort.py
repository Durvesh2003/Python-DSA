# input = [5,1,6,8,2,4,9]
# output= [1,2,4,5,6,8,9]

def Bubble_sort(nums,n):
    for i in range(n-2,-1,-1):
        for j in range(0,i+1):
            if nums[j]> nums[j+1]:
                nums[j],nums[j+1] = nums[j+1],nums[j]
    return nums

nums = [5,1,6,8,2,4,9]
n = len(nums)
print(Bubble_sort(nums,n))




# Best case something (lectur-20
""")
def Bubble_sort(nums,n):
    is_swap = False
    for i in range(n-2,-1,-1):
        for j in range(0,i+1):
            if nums[j]> nums[j+1]:
                nums[j],nums[j+1] = nums[j+1],nums[j]
                is_swap = True
            else :
                return is_swap
        

nums = [5,1,6,8,2,4,9]
n = len(nums)
print(Bubble_sort(nums,n))
"""