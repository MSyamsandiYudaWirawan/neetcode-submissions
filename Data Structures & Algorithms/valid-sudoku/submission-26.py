class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = []
        cols = []
        boxs = []

        for i in range(9):
            rows.append(set())
            cols.append(set())
            boxs.append(set())
        
        for row in range(9):
            for col in range(9):
                c = board[row][col]
                if c == '.':
                    continue
                n = int(c)
                iBox = (row//3)*3 + (col//3)
                if n in rows[row] or n in cols[col] or n in boxs[iBox]:
                    return False
                rows[row].add(n)
                cols[col].add(n)
                boxs[iBox].add(n)
        return True

        