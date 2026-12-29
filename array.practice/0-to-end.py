nums = [10,20,30,0,50,0,40]
write = 0
for read in range(len(nums)):
    if nums[read]!=0:
        nums[write]=nums[read]
        write = write+1
print(nums)    

for i in range(write,(len(nums))):
    nums[i]=0         
print(nums)    