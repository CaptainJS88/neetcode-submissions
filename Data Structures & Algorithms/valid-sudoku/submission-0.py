class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # naive solution - multiple for loops? 
        # We can have 3 different checks?
        
        for rowidx, row in enumerate(board):
            nums = [cell for cell in row if cell != '.']
            if len(set(nums)) < len(nums): 
                return False
        
        for i in range(9):
            col = []
            for j in range(9):
                if board[j][i] != '.':
                    col.append(board[j][i])
            if len(set(col)) < len(col):
                return False
        
        squares = collections.defaultdict(set)
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in squares[(r // 3, c // 3)]:
                    return False
                squares[(r // 3, c // 3)].add(board[r][c])
        
        return True

            
    

