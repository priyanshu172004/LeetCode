class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])

        visited = [[False] * n for _ in range(m)]
        result = []

        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and visited[i][j] == False:
                    coordinates = [i, j, i, j]
                    self.dfs(land, i, j, visited, coordinates)
                    result.append(coordinates)

        return result

    def dfs(self, matrix: List[List[int]], i: int, j: int, visited: list[list[int]], coordinates: list[int]):
        rows = len(matrix)
        cols = len(matrix[0])

        if i < 0 or j < 0 or i >= rows or j >= cols:
            return
        if matrix[i][j] == 0 or visited[i][j]:
            return
        visited[i][j] = True

        coordinates[2] = max(coordinates[2], i)
        coordinates[3] = max(coordinates[3], j)

        directions = [
            (-1, 0),  
            (1, 0), 
            (0, -1),
            (0, 1)
        ] 
        for dx, dy in directions:
            self.dfs(matrix, i + dx, j + dy, visited, coordinates)
