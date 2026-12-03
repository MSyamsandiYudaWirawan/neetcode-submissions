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
                num = ord(c) - ord('0')
                iBox = (row//3)*3 + (col//3)

                if num in rows[row] or num in cols[col] or num in boxs[iBox]:
                    return False
                rows[row].add(num)
                cols[col].add(num)
                boxs[iBox].add(num)
        
        return True

        