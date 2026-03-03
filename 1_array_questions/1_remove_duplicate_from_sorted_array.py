# class Solution:
#     def removeDuplicates(self, nums: list[int]) -> int:
#         i=0
#         while i+1 < len(nums):
#             if nums[i]==nums[i+1]:
#                 nums= nums[:i]+ nums[i+1:]
#             else:
#                 i+=1
#         return nums
    

# obj= Solution()

# lis= obj.removeDuplicates([0,0,1,1,1,2,2,3,3,4])

# print(lis)


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        i=0 # slow pointer

        for j in range(1, len(nums)): # j is called fast pointer
            if nums[j]!=nums[i]:
                i+=1
                nums[i]= nums[j]
        
        return i+1, nums
    

obj= Solution()

lis= obj.removeDuplicates([0,0,1,1,1,2,2,3,3,4])

print(lis)