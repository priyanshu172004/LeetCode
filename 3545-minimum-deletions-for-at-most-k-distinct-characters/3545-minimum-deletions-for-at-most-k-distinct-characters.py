class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        hashMap = {}
        for char in s:
            hashMap[char] = hashMap.get(char, 0) + 1
        hashMap = dict(sorted(hashMap.items(), key = lambda item: item[1], reverse = True))

        deleteCount = 0
        while len(hashMap) > k:
            last = hashMap.popitem()
            deleteCount += last[1]
        return deleteCount
            
        