class Solution:
    # thoughts/ideas:
    # - run a dfs on each grid cell
    # - remember path (backtracking)
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        def neighbours(row, col):
            for d_row, d_col in directions:
                n_row = row + d_row
                n_col = col + d_col
                if n_row >= 0 and n_row < len(board) and n_col >= 0 and n_col < len(board[0]):
                    yield n_row, n_col

        visited = set()        
        def dfs(row, col, i):
            if (row, col) in visited or board[row][col] != word[i]:
                return False

            if i == len(word) - 1:
                return True

            visited.add((row, col))

            for next_row, next_col in neighbours(row, col):
                if dfs(next_row, next_col, i + 1):
                    return True

            visited.remove((row, col))
            return False

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col, 0):
                    return True
        
        return False