class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        """
            1- la somme des deux nmbre cons
            2- la diff de la somme et target
            3- si diff == target => return lindex de les deux nmbres
            si non => go next number
            4- return [index de 1er nmbre , index 2eme nmbr]
        """
        for i in range(len(nums)): 
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
                
        return None