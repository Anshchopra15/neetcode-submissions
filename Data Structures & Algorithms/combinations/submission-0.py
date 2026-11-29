class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums = []
        i = 1
        while(n>0):
            nums.append(i)
            i+=1
            n-=1
        ans = []
        subset = []    
        def recursion(start):
            if len(subset) == k:
                ans.append(subset.copy())
            for i in range(start,len(nums)):
                subset.append(nums[i])
                recursion(i+1)
                subset.pop()
        recursion(0)
        return ans       