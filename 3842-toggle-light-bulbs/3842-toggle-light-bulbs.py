class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hashMap = {}
        for bulb in bulbs:
            hashMap[bulb] = hashMap.get(bulb, 0) + 1
        result = []
        for bulb in hashMap:
            if hashMap[bulb] % 2 != 0:
                result.append(bulb)
        result.sort()
        return result
