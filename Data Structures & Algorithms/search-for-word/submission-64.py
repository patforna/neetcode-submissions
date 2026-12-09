class Solution:
    # Approach: iterative DFS with backtracking, using an explicit stack instead of recursion.
    #
    # - Try every cell as the start of the word. From a start, walk the grid with a stack of
    #   (i, cell) entries: "cell should match word[i]".
    # - On each pop: skip the cell if it's already on the current path or doesn't match
    #   word[i]. Otherwise add it to the path (visited), return True if it was the last
    #   letter, and push its neighbours for word[i + 1].
    #
    # The tricky bit: visited must hold exactly the cells on the CURRENT path. When a
    # branch dead-ends, its cells have to come out again, or other branches can't use them.
    # Recursion does that for free (remove after the loop over neighbours, when the call
    # returns). An iterative loop has no such moment, so we create one: before pushing a
    # cell's neighbours, push an un-visit marker (-1, cell). The stack is LIFO, so the
    # marker is only popped once everything pushed above it is done, i.e. once the cell's
    # whole subtree has been explored. Popping it = the backtracking step: un-visit the cell.
    #
    # Without the marker, a cell matched on a branch that later dead-ends stays in visited
    # forever, e.g. board [["A","A","A"],["A","B","A"]], word "BAAAA" wrongly returns False.
    #
    # Alternative: carry a visited set per stack entry, (i, cell, visited), and give the
    # children a new set: visited | {cell}. Nothing to undo, but every step copies a set.
    #
    # Time: O(m·n·4^L), L = len(word): up to L levels, each with at most 4 neighbours.
    # Space: O(L): visited holds one path, the stack a few siblings and a marker per level.

    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def adjacents(row, col):
            # in-bounds neighbours: right, left, down, up
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr, nc = row + dr, col + dc
                if nr >= 0 and nc >= 0 and nr < len(board) and nc < len(board[0]):
                    yield (nr, nc)

        def dfs(row, col, i):
            cell = (row, col)
            visited = set()            # cells on the current path only
            stack = [(0, cell)]        # (i, cell): cell should match word[i]
            while stack:
                i, cell = stack.pop()
                if i == -1:            # un-visit marker: cell's whole subtree is done
                    visited.remove(cell)  # backtrack: free the cell for other branches
                    continue

                if cell in visited:    # already on the current path
                    continue
                visited.add(cell)

                if i >= len(word) or board[cell[0]][cell[1]] != word[i]:
                    visited.remove(cell)  # dead end right here: undo the add
                    continue

                if i == len(word) - 1: # matched up to the last char!
                    return True

                stack.append((-1, cell))  # pushed BELOW the neighbours, so popped after them
                for adj_cell in adjacents(*cell):
                    stack.append((i + 1, adj_cell))

            return False               # every path from this start dead-ended

        for row in range(len(board)):
            for col in range(len(board[0])):
                if dfs(row, col, 0):
                    return True

        return False
