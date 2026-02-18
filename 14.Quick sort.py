def Partiton(nums,Low,High):
    if len(nums)<=1:
        return nums
    pivot= nums[Low]
    i = Low
    j = High
    while i<j:
        while nums[i]<pivot and i<= High:
            i+=1
        while nums[j]>pivot and j >=Low:
            j-=1
        if i<j:
            nums[i],nums[j]= nums[j],nums[i]
    return j

def Quick_sort(nums,Low,High):
    if Low<High:
        pivot_index = Partiton(nums,Low,High)
        Quick_sort(nums,Low,pivot_index-1)
        Quick_sort(nums,pivot_index+1,High)
    
nums = [4,1,7,6,3,2,8]
print(Quick_sort(nums,0,len(nums)-1))
print(nums)
