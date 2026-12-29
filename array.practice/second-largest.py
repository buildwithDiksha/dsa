arr = [10, 40, 20, 50, 30]

largest = arr[0]
second_largest=arr[1]

if(second_largest>largest):
    largest,second_largest=second_largest,largest

for num in arr[2:]:
    if num>largest:
        second_largest=largest
        largest=num

    elif(num>second_largest):
        second=num
print(largest)
print("Second largest = ",second_largest)        


