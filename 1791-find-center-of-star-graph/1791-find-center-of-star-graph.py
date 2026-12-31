class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        hashMap = {}
        for lst in edges:
            for i in lst:
                hashMap[i] = hashMap.get(i, 0) + 1
        max_val = 0
        maxx_key = None
        for key, val in hashMap.items():
            if val > max_val:
                max_val = val
                max_key = key
        return max_key
            
        