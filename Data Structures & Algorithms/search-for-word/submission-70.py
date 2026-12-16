# class Solution:
#     # thoughts/ideas:
#     # - go through grid, on each board start a dfs with backtracking
#     # - gotcha: visited set is per dfs, not global (like, for example, floodfill)
#     def exist(self, board: List[List[str]], word: str) -> bool:
        
#         rows, cols = len(board), len(board[0])

#         def adjacents(r, c):
#             for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
#                 nr, nc = r + dr, c + dc
#                 if 0 <= nr < rows and 0 <= nc < cols:
#                     yield nr, nc

#         visited = set()
#         def dfs(r, c, i):
#             if (r, c) in visited or i >= len(word) or board[r][c] != word[i]:
#                 return False

#             if i == len(word) - 1:
#                 return True

#             visited.add((r, c))
#             for ar, ac in adjacents(r, c):
#                 if dfs(ar, ac, i + 1):
#                     return True

#             visited.remove((r, c))
#             return False
            

#         for r in range(len(board)):
#             for c in range(len(board[0])):
#                 if dfs(r, c, 0):
#                     return True

#         return False

# redo #7
class Solution:
    # thoughts/ideas:
    # - backtracking
    # - dfs starting on each cell
    # - gotcha: visited set for each dfs (unlike flood fill)
    def exist(self, board: List[List[str]], word: str) -> bool:

        rows, cols = len(board), len(board[0])

        def adjacents(r, c):
            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    yield nr, nc

        visited = set()
        def dfs(r, c, i):
            if (r, c) in visited or i >= len(word) or board[r][c] != word[i]:
                return False

            if i == len(word) - 1:
                return True

            visited.add((r, c))
            for ar, ac in adjacents(r, c):
                if dfs(ar, ac, i + 1):
                    return True
            visited.remove((r, c))
            
            return False

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False




        






        






        






        






        