nums=[1,2,3,4]
target=6
i=0
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if(nums[i]+nums[j]==target):
            print(i,j)
#O(n^2)
