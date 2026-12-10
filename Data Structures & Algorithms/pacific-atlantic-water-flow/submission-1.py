from collections import deque

class Solution:
    # key insight:
    # - run two flood fills - one from the each cell on the pacific side and one from the atlantic side
    # - if any of the flooded cells intersect, that's the result.
    # - it's O(n*m) because there visited set(s) is shared, so each cell gets visited at most once (or twice technically for the overlapping ones - still O(n*m) though)
    # - GOTCHA/TRICK: start by putting all the pacific/atlantic cells on the queue (multi-source BFS)
    # - GOTCHA: need to explore all directions as, once inside the grid, the path can go anywhere (think: around a ridge)    
    # - GOTCHA/REMEMBER: BFS - always check visited, add to queue, add to visited (not on dequeueing)
    # - Had to look up: set intersection operator: a & b
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        def adjacents(r, c):
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if nr >= 0 and nc >= 0 and nr < len(heights) and nc < len(heights[0]):
                    yield nr, nc

        
        def fill(start_cells): # multi-source BFS
            q = deque(start_cells) # all in the queue at once
            visited = set(q)       # GOTCHA/TRICK: every start counts as visited before the BFS begins

            while q:
                r, c = q.popleft()
                for nr, nc in adjacents(r, c):
                    ncell = (nr, nc)
                    if ncell not in visited and heights[r][c] <= heights[nr][nc]:
                        q.append(ncell)
                        visited.add(ncell)

            return visited
        
        rows, cols = len(heights), len(heights[0])
        pacific_flood = fill([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
        atlantic_flood = fill([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])

        return [[r, c] for r, c in pacific_flood & atlantic_flood]