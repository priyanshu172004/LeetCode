class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        hashMap = {}
        temp = {}

        for i in range(len(mappings)):
            first = mappings[i][0]
            second = mappings[i][1]

            if first not in hashMap:
                hashMap[first] = second
            else:
                if first not in temp:
                    temp[first] = set()

                temp[first].add(second)

        for i in range(len(s) - len(sub) + 1):
            new_s = list(sub)

            for j in range(len(sub)):
                if sub[j] in hashMap and s[i + j] == hashMap[sub[j]]:
                    continue

                elif sub[j] in temp and s[i + j] in temp[sub[j]]:
                    continue

                elif sub[j] == s[i + j]:
                    continue

                else:
                    break
            else:
                return True

        return False