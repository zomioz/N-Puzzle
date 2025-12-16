from Heuristic import heuristic_v2

class Data:
    __slots__ = ('current', 'hash', 'goal', 'goal_hash', 'depth', 'size', 
                 'zero_pos', 'goal_positions', 'parent_hash', 'score')
    
    def __init__(self, current, goal, depth, size, zero_pos=None, goal_positions=None):
        # Store as 1D tuple directly (faster)
        if isinstance(current[0], tuple):
            # Convert 2D to 1D
            self.current = tuple(val for row in current for val in row)
        else:
            self.current = current
            
        self.hash = hash(self.current)
        self.goal = goal if isinstance(goal, tuple) and not isinstance(goal[0], tuple) else tuple(val for row in goal for val in row)
        self.goal_hash = hash(self.goal)
        self.depth = depth
        self.size = size
        self.parent_hash = None  # Only store hash, not full node
        
        # Find zero position once (or use provided position)
        if zero_pos is None:
            self.zero_pos = self.current.index(0)
        else:
            self.zero_pos = zero_pos if isinstance(zero_pos, int) else zero_pos[0] * size + zero_pos[1]
        
        # Cache goal positions (computed once for root node, shared for successors)
        if goal_positions is None:
            self.goal_positions = {}
            # Work directly with 1D goal
            goal_flat = self.goal
            for idx, val in enumerate(goal_flat):
                self.goal_positions[val] = (idx // size, idx % size)
        else:
            self.goal_positions = goal_positions
        
        self.score = self.create_score()
    
    def _to_2d(self, flat):
        """Convert 1D tuple to 2D for compatibility"""
        size = self.size
        return tuple(flat[i*size:(i+1)*size] for i in range(size))


    def create_score(self):
        # Use heuristic_v2 for better performance (Manhattan + Linear Conflict)
        self.score = heuristic_v2(self)
        return self.score


    def generate_successors(self):
        """Generate all valid successor states - ultra optimized"""
        zero_idx = self.zero_pos
        size = self.size
        row, col = zero_idx // size, zero_idx % size
        
        current = self.current
        goal = self.goal
        depth = self.depth + 1
        goal_positions = self.goal_positions
        curr_hash = self.hash
        
        successors = []
        
        # Pre-compute valid moves
        if row > 0:  # up
            new_idx = zero_idx - size
            new_state = list(current)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            new_node = Data.__new__(Data)
            new_node.current = tuple(new_state)
            new_node.hash = hash(new_node.current)
            new_node.goal = goal
            new_node.goal_hash = self.goal_hash
            new_node.depth = depth
            new_node.size = size
            new_node.zero_pos = new_idx
            new_node.goal_positions = goal_positions
            new_node.parent_hash = curr_hash
            new_node.score = heuristic_v2(new_node)
            successors.append(new_node)
            
        if row < size - 1:  # down
            new_idx = zero_idx + size
            new_state = list(current)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            new_node = Data.__new__(Data)
            new_node.current = tuple(new_state)
            new_node.hash = hash(new_node.current)
            new_node.goal = goal
            new_node.goal_hash = self.goal_hash
            new_node.depth = depth
            new_node.size = size
            new_node.zero_pos = new_idx
            new_node.goal_positions = goal_positions
            new_node.parent_hash = curr_hash
            new_node.score = heuristic_v2(new_node)
            successors.append(new_node)
            
        if col > 0:  # left
            new_idx = zero_idx - 1
            new_state = list(current)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            new_node = Data.__new__(Data)
            new_node.current = tuple(new_state)
            new_node.hash = hash(new_node.current)
            new_node.goal = goal
            new_node.goal_hash = self.goal_hash
            new_node.depth = depth
            new_node.size = size
            new_node.zero_pos = new_idx
            new_node.goal_positions = goal_positions
            new_node.parent_hash = curr_hash
            new_node.score = heuristic_v2(new_node)
            successors.append(new_node)
            
        if col < size - 1:  # right
            new_idx = zero_idx + 1
            new_state = list(current)
            new_state[zero_idx], new_state[new_idx] = new_state[new_idx], new_state[zero_idx]
            new_node = Data.__new__(Data)
            new_node.current = tuple(new_state)
            new_node.hash = hash(new_node.current)
            new_node.goal = goal
            new_node.goal_hash = self.goal_hash
            new_node.depth = depth
            new_node.size = size
            new_node.zero_pos = new_idx
            new_node.goal_positions = goal_positions
            new_node.parent_hash = curr_hash
            new_node.score = heuristic_v2(new_node)
            successors.append(new_node)
        
        return successors

    def print_data(self):
        print("Size:", self.size, "Depth:", self.depth, "Score:", self.score)
        # Convert 1D to 2D for display
        for i in range(self.size):
            row = self.current[i*self.size:(i+1)*self.size]
            print(row)