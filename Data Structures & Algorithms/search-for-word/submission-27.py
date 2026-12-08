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

        path = []        
        def dfs(row, col):
            visited.add((row, col))
            path.append(board[row][col])

            if "".join(path) == word:
                return True

            if len(path) > len(word):
                path.pop()
                visited.remove((row, col))
                return False 

            for next_row, next_col in neighbours(row, col):
                if (next_row, next_col) not in visited:
                    if dfs(next_row, next_col):
                        return True

            path.pop()
            visited.remove((row, col))
            return False

        for row in range(len(board)):
            for col in range(len(board[0])):
                visited = set()
                if dfs(row, col):
                    return True
        
        return False