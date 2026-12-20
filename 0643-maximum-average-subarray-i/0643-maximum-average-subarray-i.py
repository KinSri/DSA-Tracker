class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n=len(nums)
        l=0
        r=k-1
        sum=0
        for i in range(l,r+1):
            sum+=nums[i]
            avg=sum/k
            max_avg=avg
        while(r<n-1):
            sum-=nums[l] 
            l+=1
            r+=1
            sum+=nums[r]
            avg=sum/k
            max_avg=max(max_avg,avg)
        return max_avg    

        