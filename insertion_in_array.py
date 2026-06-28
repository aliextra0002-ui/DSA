arr = [1,2,4,5,None]
n = 4
index = 2

for i in range (n, index,-1):
    arr[i] = arr[i -1]

arr[index]=3
n += 1
print(arr)    