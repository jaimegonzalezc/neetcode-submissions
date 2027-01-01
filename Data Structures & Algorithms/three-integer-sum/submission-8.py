class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        ordenada = sorted(nums)
        for i in range(len(ordenada) - 2):
            if ordenada[i] > 0:
                break
            if i > 0 and ordenada[i] == ordenada[i - 1]:
                continue
            j, k, target = i + 1, len(ordenada) - 1, -ordenada[i]
            while j < k:
                n = ordenada[j] + ordenada[k]
                if n == target:
                    result.append([ordenada[i], ordenada[j], ordenada[k]])
                    j += 1
                    k -= 1
                    while j < k and ordenada[j] == ordenada[j - 1]:
                        j += 1
                    while j < k and ordenada[k] == ordenada[k + 1]:
                        k -= 1
                elif n < target:
                    j += 1
                else:
                    k -= 1
        return result
