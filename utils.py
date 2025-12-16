def create_goal_lst(size):
        """Create goal state in spiral pattern (snail solution)"""
        grid = [[0 for _ in range(size)] for _ in range(size)]
        
        num = 1
        top, bottom = 0, size - 1
        left, right = 0, size - 1
        
        while top <= bottom and left <= right:
            # Move right along top row
            for col in range(left, right + 1):
                grid[top][col] = num % (size * size)
                num += 1
            top += 1
            
            # Move down along right column
            for row in range(top, bottom + 1):
                grid[row][right] = num % (size * size)
                num += 1
            right -= 1
            
            # Move left along bottom row
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    grid[bottom][col] = num % (size * size)
                    num += 1
                bottom -= 1
            
            # Move up along left column
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    grid[row][left] = num % (size * size)
                    num += 1
                left += 1
        
        return tuple(tuple(row) for row in grid)