arr = [1, 2, 3, 4, 5, 6]
left = 0
right=len(arr)-1

while left<right:
    if arr[left]%2==0:
        left+=1

    elif arr[right]%2!=0:
        right-=1

    else:
        arr[left],arr[right]=arr[right],arr[left]

print(arr)                