# Given an array, move all non-zero elements to the beginning while maintaining their original order.

arr=[0,2,0,4,5,0,7]
write = 0
for read in range(len(arr)):
    if arr[read]!=0:
        arr[write]=arr[read]
        write+=1

print(arr[:write])    

    