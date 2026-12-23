from collections import deque

class Solution:
    # thoughts/ideas:
    # flood fill from both sides - return intersection
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows, cols = len(heights), len(heights[0])

        def adjacents(r, c):
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    yield nr, nc

        def flood(start_cells):
            q = deque(start_cells)
            visited = set(start_cells)
            while q:
                r, c = q.popleft()
                for ar, ac in adjacents(r, c):
                    if (ar, ac) not in visited and heights[r][c] <= heights[ar][ac]:
                        q.append((ar, ac))
                        visited.add((ar, ac))

            return visited

        pacific_cells = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        atlantic_cells = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]

        return [[r, c] for r, c in flood(pacific_cells) & flood(atlantic_cells)]