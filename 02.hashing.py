# Hashing means prestoring values in some datastructure like list,dict,sets and then ftching it

#eg- Q) n=  [5,3,2,2,1,5,5,7,5,10]
#       m = [10,111,1,9,5,67,2]
#       to  chek m elements occur how many times in n elements
#       Constraints:
#           1) 1<=n[i]<=10
#           2) n can have 10**8 elements
#           3) m can also have 10**8 elements

"""
n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

for num in m:
    count = 0
    for x in n:
        if x == num:
            count +=1
    print(count)
"""

# TC = O(m*n)        : (10**8) * (10**8) = 10**16    Therefore if number of operstion/elements are more than 10**8 than error 
# SC = O(1)                                          will be TLE


# Hashing Method:
"""
n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

hash_list = [0]*11                 # means = [0,0,0,0,0,0,0,0,0,0,0]
                                   #Hashlist takes values from only 0 to 1
for num in n:
    hash_list[num] +=1
for num in m:
    if num<1 or num >10:
        print(0)
    else:
        print(hash_list[num])
"""

# Now TC = O(n + m )  = 10**8 + 10**8 = 2*10**8 = 10**8  and SC = O(11)= O(1)


# Same question using dictionary:

n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

output = dict()
for num in range(0,len(n)):
    if n[num] in output:
        output[n[num]] += 1
    else:
        output[n[num]] = 1
#print(output)
for num in range(0,len(m)):
    if m[num] not in output:
        print(0)
    else:
        print(output[m[num]])