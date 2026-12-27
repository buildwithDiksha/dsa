arr=[10,40,80,70,80,60,80]
largest=arr[0]
count = 0
for i in range(len(arr)):
    if arr[i]>largest:
        largest=arr[i]
        count = 1
    elif arr[i]==largest:
        count = count+1
print(count)      








# for i in range(len(arr)):
#     if arr[i]==largest:
#         count= count+1
# print(count)       