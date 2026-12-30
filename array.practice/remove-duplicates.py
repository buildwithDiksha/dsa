# Given an integer array nums sorted in non-decreasing order, remove duplicate values in-place so that each unique element appears exactly once.
# Keep the unique elements in their original order.
# Return k, the number of unique elements.

# k = 5
# nums = [0, 1, 2, 3, 4]

nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
k =1
for i in range(1,len(nums)):
    if nums[i]!=nums[k-1]:
        nums[k]=nums[i]
        k+=1
print(k)        


