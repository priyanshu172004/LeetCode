class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        cnt = lights.count(0)
        if cnt == n:
            return (n // 3) + (1 if n % 3 else 0)

        prefix = [0] * (n + 1)

        for i in range(n):
            if lights[i] != 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                prefix[left] += 1
                prefix[right + 1] -= 1

        count = 0
        result = 0
        visible = 0

        for i in range(n):
            visible += prefix[i]

            if visible == 0:
                count += 1
            else:
                result += (count + 2) // 3
                count = 0

        result += (count + 2) // 3
        return result