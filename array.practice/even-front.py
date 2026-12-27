arr = [3,5,2,7,4,9,8,1]
write = 0
for read in range(len(arr)):
    if arr[read]%2==0:
        arr[write]=arr[read]
        write=write+1
print(arr)        