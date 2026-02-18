#ascii value for lower letters is 97 - 121

s ="azyxyyzaaaa"

q =["d","a","y","z"]

hash_list = [0]*26

for ch in s:
    ascii_val = ord(ch)               # ord() function is used to convert char into ascii value
    index = ascii_val - 97
    hash_list[index] += 1

for ch in q:
    ascii_val = ord(ch)               # ord() function is used to convert char into ascii value
    index = ascii_val - 97
    print(hash_list[index])
    