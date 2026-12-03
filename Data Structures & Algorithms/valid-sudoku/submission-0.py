class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = {i: set() for i in range(9)}
        col = {i: set() for i in range(9)}
        boxes = {i: set() for i in range(9)}

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == '.':
                    continue
                box_index = (i//3) * 3 + (j // 3)
                if val in row[i]:
                    return False
                if val in col[j]:
                    return False
                if val in boxes[box_index]:
                    return False
                row[i].add(val)
                col[j].add(val)
                boxes[box_index].add(val)
        return True