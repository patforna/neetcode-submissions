from collections import deque

LAND = "1"
class Solution:

    # thoguhts/ideas
    # - dfs or bfs (we'll do bfs) starting on each cell
    # - basically flood fill
    # - count how many "flood fills" we need
    def numIslands(self, grid: List[List[str]]) -> int:

        def adjacents(row, col):
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                r, c = row + dr, col + dc
                if r >= 0 and c >= 0 and r < len(grid) and c < len(grid[0]):
                    yield (r, c)

        
        q = deque()
        count = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                cell = (r, c)
                if grid[r][c] == LAND and cell not in visited:
                    count += 1
                    q.append(cell)
                    visited.add(cell)
                    
                while q:                
                    for ac in (adjacents(*q.popleft())):
                        if grid[ac[0]][ac[1]] == LAND and ac not in visited:
                            q.append(ac)
                            visited.add(ac)

        return count