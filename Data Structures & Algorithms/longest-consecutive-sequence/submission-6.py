class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:#
        bigSet = set(nums)
        bang = 1

        if len(nums) == 1 or len(nums) ==0:
            return len(nums)

        # for num in nums:
        #     if num - 1 in bigSet:
        #         #Start building
        #         counter = 2
        #         temp = num
        #         while temp + 1 in bigSet:
        #             counter+=1
        #             temp+=1
        #         bang = max(counter, bang)
        # return bang
        m = 0
        for num in bigSet:
            counter = 0    
            if num - 1 not in bigSet:
                temp = num
                while temp in bigSet:
                    temp +=1
                    counter +=1
                m = max(counter,m)
        return m
