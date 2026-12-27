arr= [2,3,4,3,3,3,5]
val = 3
write = 0
for read in range(len(arr)):
    if arr[read]!=val:
        arr[write]=arr[read]
        write = write+1

print(write)
print(arr[:write])        
