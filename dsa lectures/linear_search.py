arr = [1,2,3,4,5]
n = len(arr)
target = 9
foundindex = -1

for i in range (n):
    if arr[i] == target:
        foundindex = i
        break
if foundindex != -1:
    print("Your element is at" , foundindex,"th index")
else:
    print("no index found here")