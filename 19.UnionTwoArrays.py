def Union_arrays(arr1,arr2):
    result = []
    for num in arr1:
        if num not in result:
            result.append(num)
    for num in arr2:
        if num not in result:
            result.append(num)
    return result

arr1 = [1,2,3,4,5]
arr2 = [1,2,7,9,8]
print(Union_arrays(arr1,arr2))