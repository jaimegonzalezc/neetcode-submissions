class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        ordenada = sorted(nums)
        final, maximo = 1, 1
        for i in range(len(ordenada)):
            if i != 0 and ordenada[i] - ordenada[i - 1] <= 1:
                if ordenada[i] - ordenada[i - 1] == 1: maximo += 1                
            else: 
                if maximo > final: final = maximo
                maximo = 1
            if maximo > final: final = maximo
        return final