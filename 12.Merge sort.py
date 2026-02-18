def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid = len(arr)//2
    Left = arr[:mid]
    Right= arr[mid:]

    Left = merge_sort(Left)
    Right= merge_sort(Right)
    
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




arr = [3,1,2,4,1,5,2,6,4]
print(merge_sort(arr))

