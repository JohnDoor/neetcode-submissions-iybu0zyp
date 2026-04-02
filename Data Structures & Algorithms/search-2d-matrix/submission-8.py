class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row_up, row_down = 0, len(matrix) - 1
        col_l, col_r = 0, len(matrix[0]) - 1
        while row_up <= row_down:
            row_m = row_up + (row_down - row_up)//2
            if matrix[row_m][col_r] < target:
                row_up = row_m + 1
            elif matrix[row_m][0] > target:
                row_down = row_m - 1
            else:
                while col_l <= col_r:
                    col_m = col_l + (col_r - col_l)//2
                    if matrix[row_m][col_m] < target:
                        col_l = col_m +1
                    elif matrix[row_m][col_m] > target:
                        col_r = col_m -1
                    else:
                        return True
                return False
        return False