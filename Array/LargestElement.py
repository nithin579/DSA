class Solution:
    def largestElement(self, nums):
        temp=nums[0]
        for i in range(len(nums)):
            if(temp<nums[i]):
                temp=nums[i]
            
        return temp
        
s = Solution()
print(s.largestElement([3, 7, 1, 9, 4,11]))
# mistake i used: improper use of return inside the for loop,as it had terminated the function