class Solution:
    # thoughts/ideas:
    # on each cell, start a dfs, recording path. if path matches word, return
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def adjacents(row, col):
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = row + dr, col + dc
                if nr >= 0 and nc >= 0 and nr < len(board) and nc < len(board[0]):
                    yield (nr, nc)
        
        path = []
        visited = set()
        def dfs(row, col):
            cell = (row, col)
            if cell in visited or len(path) >= len(word):
                return False
            
            path.append(board[row][col])
            visited.add(cell)
            if len(path) == len(word) and "".join(path) == word:
                return True

            for adj_row, adj_col in adjacents(row, col):
                if dfs(adj_row, adj_col):
                    return True
            
            path.pop()
            visited.remove(cell)
            return False

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col):
                    return True

        return False                