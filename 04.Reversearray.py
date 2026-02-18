# Reversing array without using reverse function in direct method and using recursion 
# Method 1

       

'''x
def rev_array(num,left,right):
        if left>=right:
                return num
        else:
             num[left],num[right] = num[right],num[left]     
        return rev_array(num,left + 1,right - 1 )
num = [5 ,7 ,3, 2, 6, 1, 5, 9]
#print(num)       
print(rev_array(num,0,len(num)-1))
'''


# Using While loop

def reverse_arr(nums,L,R):
        while L<R:
              nums[L],nums[R] = nums[R],nums[L]
              L += 1
              R -= 1
        return nums
nums = [5 ,7 ,3, 2, 6, 1, 5, 9]
print(reverse_arr(nums,0,len(nums)-1))
