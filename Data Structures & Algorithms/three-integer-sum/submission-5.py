class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        ordenada = sorted(nums)
        for i in range(len(ordenada)):
            j, k, target = i+1, len(ordenada) - 1, -ordenada[i]
            while j < k:
                n = ordenada[j] + ordenada[k]
                if n == target:
                    if [ordenada[i], ordenada[j], ordenada[k]] not in result:
                        result.append([ordenada[i], ordenada[j], ordenada[k]])
                if n < target:
                    j+=1
                else: 
                    k-=1
        return result
