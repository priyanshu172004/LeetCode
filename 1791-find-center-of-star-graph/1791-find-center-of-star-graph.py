class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        edge1 = edges[0][0]
        edge2 = edges[0][1]
        return edge1 if edge1 in edges[1] else edge2 