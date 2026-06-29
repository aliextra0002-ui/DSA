arr = [1,2,3,4,5]
n = 5
index = 2

for i in range (index, n-1):
    arr[i] = arr[i +1]

arr[n-1] = None
n -=1
print(arr)   
