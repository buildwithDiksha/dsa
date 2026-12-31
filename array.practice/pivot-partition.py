arr = [9, 12, 5, 10, 14, 3, 10]
pivot = 10

small  =[]
equal=[]
large=[]

for num in arr:
    if num<pivot:
        small.append(num)

    elif num==pivot:
        equal.append(num)

    else:
        large.append(num)

result= small+equal+large

print(result)        



