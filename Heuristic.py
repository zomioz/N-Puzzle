def check_wrong_tiles(data: object):

    count = 0
    for i in range(len(data.current)):
        for j in range(len(data.current[i])):
            if data.current[i][j] != data.goal[i][j]:
                count += 1
    return count


def manhattan_distance(data: object):
    """Calculate Manhattan distance - optimized for 1D tuple"""
    distance = 0
    goal_positions = data.goal_positions
    size = data.size
    
    # Work directly with 1D tuple
    for idx, value in enumerate(data.current):
        if value != 0:
            curr_i, curr_j = idx // size, idx % size
            goal_i, goal_j = goal_positions[value]
            distance += abs(curr_i - goal_i) + abs(curr_j - goal_j)
    
    return distance



def linear_conflict(data: object):
    """Optimized Linear Conflict for 1D tuple"""
    conflicts = 0
    size = data.size
    goal_positions = data.goal_positions
    current = data.current
    
    # Check row conflicts
    for i in range(size):
        row_tiles = []
        for j in range(size):
            idx = i * size + j
            value = current[idx]
            if value != 0:
                goal_i, goal_j = goal_positions[value]
                if goal_i == i:
                    row_tiles.append((j, goal_j))
        
        for idx1 in range(len(row_tiles)):
            for idx2 in range(idx1 + 1, len(row_tiles)):
                curr1, goal1 = row_tiles[idx1]
                curr2, goal2 = row_tiles[idx2]
                if goal1 > goal2:
                    conflicts += 1
    
    # Check column conflicts
    for j in range(size):
        col_tiles = []
        for i in range(size):
            idx = i * size + j
            value = current[idx]
            if value != 0:
                goal_i, goal_j = goal_positions[value]
                if goal_j == j:
                    col_tiles.append((i, goal_i))
        
        for idx1 in range(len(col_tiles)):
            for idx2 in range(idx1 + 1, len(col_tiles)):
                curr1, goal1 = col_tiles[idx1]
                curr2, goal2 = col_tiles[idx2]
                if goal1 > goal2:
                    conflicts += 1
    
    return conflicts * 2


def heuristic_v2(data: object):
    """
    Enhanced heuristic combining Manhattan distance and Linear Conflict
    Ultra-optimized: calculates both in a SINGLE pass through the grid
    With slight weighting for harder puzzles
    """
    distance = 0
    conflicts = 0
    size = data.size
    goal_positions = data.goal_positions
    current = data.current
    
    # Pre-allocate row and column tile lists
    row_tiles = [[] for _ in range(size)]
    col_tiles = [[] for _ in range(size)]
    
    # SINGLE pass: calculate Manhattan AND collect tiles for conflicts
    for idx, value in enumerate(current):
        if value != 0:
            curr_i, curr_j = idx // size, idx % size
            goal_i, goal_j = goal_positions[value]
            
            # Manhattan distance
            distance += abs(curr_i - goal_i) + abs(curr_j - goal_j)
            
            # Collect for linear conflict
            if goal_i == curr_i:  # Belongs to this row
                row_tiles[curr_i].append((curr_j, goal_j))
            if goal_j == curr_j:  # Belongs to this column
                col_tiles[curr_j].append((curr_i, goal_i))
    
    # Count conflicts in rows
    for row in row_tiles:
        for i in range(len(row)):
            for j in range(i + 1, len(row)):
                if row[i][1] > row[j][1]:  # Inverted
                    conflicts += 1
    
    # Count conflicts in columns
    for col in col_tiles:
        for i in range(len(col)):
            for j in range(i + 1, len(col)):
                if col[i][1] > col[j][1]:  # Inverted
                    conflicts += 1
    
    # Slight weighting: 1.2 for heuristic helps on very hard puzzles
    # Still finds optimal or near-optimal solution
    heuristic = distance + (conflicts * 2)
    
    # For 4x4 and larger, use weighted A*
    weight = 1.0 if size <= 3 else 1.2
    
    return int(heuristic * weight) + data.depth
