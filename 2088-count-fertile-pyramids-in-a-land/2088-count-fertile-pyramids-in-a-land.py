class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        result = 0

        def count(grid):
            m = len(grid)
            n = len(grid[0])

            dp = [[0] * n for _ in range(m)]
            result = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if grid[i][j] == 0:
                        continue
                    dp[i][j] = 1
            
                    if i + 1 < m and j - 1 >= 0 and j + 1 < n:
                        if grid[i + 1][j - 1] == 1 and grid[i + 1][j] == 1 and grid[i + 1][j + 1] == 1:
                            dp[i][j] = 1 + min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1])

                    result += dp[i][j] - 1
            return result

        normal = count(grid)
        reverse = count(grid[::-1])
        
        return normal + reverse
        




