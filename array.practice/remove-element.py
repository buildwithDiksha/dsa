# Given an integer array nums and an integer val, remove all occurrences of val in place.
# Return the number of elements that are not equal to val.

# nums = [3, 2, 2, 3]
# val = 3


nums = [3,2,2,3]
val = 3
write = 0
for read in range(len(nums)):
    if nums[read]!=val:
        nums[write]=nums[read]
        write+=1
print(nums[:write])    

