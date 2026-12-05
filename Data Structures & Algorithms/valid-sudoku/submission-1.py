class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [0] * 9
        col = [0] * 9
        square = [0] * 9

        # square: row and col mod 3

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue

                d = int(board[i][j])

                if (col[j] >> d) & 1:
                    return False
                
                if (row[i] >> d) & 1:
                    return False
                
                box = (i // 3) * 3 + (j // 3)

                if (square[box] >> d) & 1:
                    return False 

                col[j] |= 1 << d
                row[i] |= 1 << d
                square[box] |= 1 << d
        return True