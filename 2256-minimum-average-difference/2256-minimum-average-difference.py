class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        prefsum=[0]*(n+1)
        for i in range(n):
            prefsum[i+1]=nums[i]+prefsum[i]
        avg_diff=float('inf')
        idx=float('inf')
        for i in range(n):
            if i<n-1:
                val1=(prefsum[i+1])//(i+1)
                val2=(prefsum[n]-prefsum[i+1]) //(n-i-1)
                avg=abs(abs(val1)-abs(val2))
                
            else:
                avg=abs(prefsum[i+1]//(i+1))
    
            if avg<avg_diff:
              avg_diff=avg
              idx=i

        return idx