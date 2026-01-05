class TicTacToe:
    def __init__(self, m=3, k=3):
        self.m = m
        self.k = k
        self.initial = [["." for _ in range(m)] for _ in range(m)]

    def player(self, board):
        marks = sum(board, [])
        return "X" if marks.count("X") == marks.count("O") else "O"

    def actions(self, board):
        output = []
        for r in range(self.m):
            for c in range(self.m):
                if board[r][c] == ".":
                    output.append((r, c))
        return output

    def result(self, board, move):
        r, c = move
        p = self.player(board)
        nxt = [row[:] for row in board]
        nxt[r][c] = p
        return nxt

    def _scan_line(self, line):
        """Checks if a single list contains k consecutive X or O."""
        if len(line) < self.k:
            return None
        streak = 1
        for i in range(1, len(line)):
            if line[i] != "." and line[i] == line[i - 1]:
                streak += 1
                if streak >= self.k:
                    return line[i]
            else:
                streak = 1
        return None

    def winner(self, board):

        # rows
        for row in board:
            w = self._scan_line(row)
            if w:
                return w

        # columns
        for c in range(self.m):
            col = [board[r][c] for r in range(self.m)]
            w = self._scan_line(col)
            if w:
                return w

        # diagonals - only check unique diagonals
        # Down-right diagonals (top-left to bottom-right)
        for c in range(self.m):
            temp = []
            r, col = 0, c
            while r < self.m and col < self.m:
                temp.append(board[r][col])
                r += 1
                col += 1
            w = self._scan_line(temp)
            if w:
                return w
        
        for r in range(1, self.m):  # Start from row 1 to avoid duplicate with (0,0)
            temp = []
            row, c = r, 0
            while row < self.m and c < self.m:
                temp.append(board[row][c])
                row += 1
                c += 1
            w = self._scan_line(temp)
            if w:
                return w

        # Down-left diagonals (top-right to bottom-left)
        for c in range(self.m):
            temp = []
            r, col = 0, c
            while r < self.m and col >= 0:
                temp.append(board[r][col])
                r += 1
                col -= 1
            w = self._scan_line(temp)
            if w:
                return w
        
        for r in range(1, self.m):  # Start from row 1 to avoid duplicate with (0,m-1)
            temp = []
            row, c = r, self.m - 1
            while row < self.m and c >= 0:
                temp.append(board[row][c])
                row += 1
                c -= 1
            w = self._scan_line(temp)
            if w:
                return w

        return None

    def terminal(self, board):
        if self.winner(board):
            return True
        return all(board[r][c] != "." for r in range(self.m) for c in range(self.m))

    def utility(self, board):
        w = self.winner(board)
        if w == "X":
            return 1
        elif w == "O":
            return -1
        return 0
