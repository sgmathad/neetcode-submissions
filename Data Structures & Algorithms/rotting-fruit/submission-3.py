class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        minutes = 0
        fresh = 0

        queue = []

        for row in range(rows):
            for col in range(cols):
                fruit = grid[row][col]
                if fruit == 2:
                    queue.append((row, col))
                elif fruit == 1:
                    fresh += 1
        

        while queue:
            has_rotten = False
            for _ in range(len(queue)):
                row, col = queue.pop(0)
                for dr, dc in directions:
                    r = row + dr
                    c = col + dc

                    if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] == 0 or grid[r][c] == 2:
                        continue
                    
                    grid[r][c] = 2
                    fresh -= 1
                    has_rotten = True
                    queue.append((r, c))
            
            if has_rotten:
                minutes += 1
            
        print(fresh)

        return minutes if fresh == 0 else -1
