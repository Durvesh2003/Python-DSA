# Merge two Sorted Arrays
# Left = [1,2,3,4]       Right=[1,1,3,4,5,6,7]

def Merge_array(Left,Right):
    result =[]
    i,j = 0,0
    n,m = len(Left),len(Right)
    while i<n and j<m:
        if Left[i] <= Right[j]:
            result.append(Left[i])
            i+=1
        else:
            result.append(Right[j])
            j+=1
    if i<n:
        while i<n:
            result.append(Left[i])
            i+=1
    if j<m:
        while j<m:
            result.append(Right[j])
            j+=1        
    return result

Left=[1,2,3,4] 
Right=[1,1,3,4,5,6,7]
print(Merge_array(Left,Right))