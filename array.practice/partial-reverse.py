arr = [10,30,40,20,50,80,70]
i = 2
j=5
while i<j:
    arr[i],arr[j]=arr[j],arr[i]
    i+=1
    j-=1
print(arr)    