def evaluate(game, board):
    m, k = game.m, game.k
    value = 0

    def score_line(line):
        nonlocal value
        if len(line) < k:
            return
        for i in range(len(line) - k + 1):
            window = line[i:i + k]
            x = window.count("X")
            o = window.count("O")
            empty = window.count(".")
            if o == 0:   # only X present
                if x == k - 1 and empty == 1:
                    value += 120
                elif x == k - 2 and empty == 2:
                    value += 15
            if x == 0:   # only O present
                if o == k - 1 and empty == 1:
                    value -= 120
                elif o == k - 2 and empty == 2:
                    value -= 15

    # rows
    for r in range(m):
        score_line(board[r])

    # cols
    for c in range(m):
        col = [board[r][c] for r in range(m)]
        score_line(col)

    # diagonals - only check unique diagonals
    # Down-right diagonals (top-left to bottom-right)
    for c in range(m):
        temp = []
        r, col = 0, c
        while r < m and col < m:
            temp.append(board[r][col])
            r += 1
            col += 1
        score_line(temp)
    
    for r in range(1, m):  # Start from row 1 to avoid duplicate with (0,0)
        temp = []
        row, c = r, 0
        while row < m and c < m:
            temp.append(board[row][c])
            row += 1
            c += 1
        score_line(temp)
    
    # Down-left diagonals (top-right to bottom-left)
    for c in range(m):
        temp = []
        r, col = 0, c
        while r < m and col >= 0:
            temp.append(board[r][col])
            r += 1
            col -= 1
        score_line(temp)
    
    for r in range(1, m):  # Start from row 1 to avoid duplicate with (0,m-1)
        temp = []
        row, c = r, m - 1
        while row < m and c >= 0:
            temp.append(board[row][c])
            row += 1
            c -= 1
        score_line(temp)

    return value
