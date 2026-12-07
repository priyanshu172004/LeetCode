class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        countBuckets = 0
        temp = [0] * len(hamsters)

        for i in range(len(hamsters)):
            if hamsters[i] == "H":
                if i > 0 and temp[i - 1] == 1:
                    continue
                    
                if i + 1 < len(hamsters) and hamsters[i + 1] == ".":
                    temp[i + 1] = 1
                    countBuckets += 1

                elif i > 0 and hamsters[i - 1] == ".":
                    temp[i - 1] = 1
                    countBuckets += 1

                else:
                    return -1
        return countBuckets