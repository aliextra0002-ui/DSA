arr = [1,2,3,4,5]
i = len(arr)

for i in range(1, len(arr)):
        arr[i] = arr[i] + arr [i-1]

print(arr);