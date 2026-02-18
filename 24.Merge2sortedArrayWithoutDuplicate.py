# Merge 2 sorted array without taking Duplicate in it
# nums1 = [1,1,1,2,4,6,7]
# nums2 = [1,2,3,6,7,8,9,10]
# Output = [1,2,3,4,6,7,8,9,10]

def Merge_array(Left,Right):
    i,j = 0,0
    n,m = len(Left),len(Right)
    result = []
    while i<n and j< m:
        if Left[i]<=Right[j]:
            if len(result)==0 or result[-1] != Left[i]:
                result.append(Left[i])
            i+=1
        else: 
            if len(result)==0 or result[-1] != Right[j]:
                result.append(Right[j])
            j+=1
    
    while i<n:
        if len(result)==0 or result[-1] != Left[i]:
                result.append(Left[i])
        i+=1
    
    while j<m:
        if len(result)==0 or result[-1] != Right[j]:
                result.append(Right[j])
        j+=1
    
    return result

Left = [1,1,1,2,4,6,7]
Right = [1,2,3,6,7,8,9,10]
print(Merge_array(Left,Right))