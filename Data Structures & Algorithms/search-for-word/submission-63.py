class Solution:
    
    # thoughts/ideas:
    # - dfs on each cell
    # - iterative dfs, with (index, cell/node) tuple on stack. on each pop, advance word pointer and keep checking if cell matches word char
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def adjacents(row, col):
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = row + dr, col + dc
                if nr >= 0 and nc >= 0 and nr < len(board) and nc < len(board[0]):
                    yield (nr, nc)

        def dfs(row, col, i):
            cell = (row, col)
            visited = set()
            stack = [(0, cell)]
            while stack:
                i, cell = stack.pop()
                if i == -1: # backtrack: cell's whole subtree is done          # new
                    visited.remove(cell)                                       # new
                    continue                                                   # new

                if cell in visited:
                    continue                    
                visited.add(cell)
                
                if i >= len(word) or board[cell[0]][cell[1]] != word[i]:
                    visited.remove(cell)
                    continue

                
                if i == len(word) - 1: # matched up to the last char!
                    return True
                
                stack.append((-1, cell)) # popped once everything pushed below is done   # new
                for adj_cell in adjacents(*cell):
                    stack.append((i + 1, adj_cell))

            return False
            # raise AssertionError("should never get here")

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col, 0):
                    return True

        return False

