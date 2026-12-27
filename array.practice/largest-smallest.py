arr = [50,70,30,90]
largest=arr[0]
smallest = arr[0]
for i in range(len(arr)):
    if arr[i]>largest:
        largest=arr[i]
    if arr[i]<smallest:
        smallest=arr[i]    
print("Largest Element : " , largest)
print("Smallest Element : ",smallest)    