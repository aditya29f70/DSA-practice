# Given an array arr[] of size n, containing elements from the range 1 to n, and each element appears at most twice, 
# return an array of all the integers that appears twice.


class Solution:
    def findDuplicates(self, arr):
        count={}
        
        for ele in arr:
            count[ele]= count.get(ele, 0)+1
            
        dupclicates=[]    
        for key in count:
            if count[key]==2:
                dupclicates.append(key)
                
        return dupclicates
        