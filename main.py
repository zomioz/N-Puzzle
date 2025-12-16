from my_class import Data
from utils import create_goal_lst
from parsing import checker_and_open
from parsing import parser_file
from parsing import create_data_class
import heapq


def count_inversions(puzzle, goal):
    """Count inversions relative to goal state"""
    # Create position mapping for goal
    goal_positions = {}
    for idx, val in enumerate(goal):
        if val != 0:
            goal_positions[val] = idx
    
    # Count inversions in puzzle relative to goal
    inversions = 0
    puzzle_without_zero = [val for val in puzzle if val != 0]
    
    for i in range(len(puzzle_without_zero)):
        for j in range(i + 1, len(puzzle_without_zero)):
            val1, val2 = puzzle_without_zero[i], puzzle_without_zero[j]
            # Check if they are inverted relative to goal
            if goal_positions[val1] > goal_positions[val2]:
                inversions += 1
    
    return inversions



def main():
    
    file = checker_and_open()
    if not file:
        return
    lst = parser_file(file)
    if not lst:
        file.close()
        return

    tpl, size = create_data_class(lst)
    goal = create_goal_lst(size)
    
    # Check if solvable FIRST!
    flat_puzzle = tuple(val for row in tpl for val in row) if isinstance(tpl[0], tuple) else tpl
    flat_goal = tuple(val for row in goal for val in row) if isinstance(goal[0], tuple) else goal

    
    data = Data(tpl, goal, 0, size)
    print("Initial state:")
    data.print_data()
    print()

    visited = set()  # Track what's in the heap to avoid duplicates
    closed = set()  # States already explored
    parent_map = {}  # hash -> (parent_hash, node) for path reconstruction
    node_cache = {data.hash: data}  # Store nodes for path reconstruction

    counter = 0
    open_heap = [(data.score, counter, data)]
    visited.add(data.hash)
    iterations = 0
    max_heap_size = 0

    while open_heap:
        if len(open_heap) > max_heap_size:
            max_heap_size = len(open_heap)
        
        # Cleanup heap if it gets too large (keep only best 80%)
        if len(open_heap) > 500000:
            print(f"\n[CLEANUP] Heap too large ({len(open_heap):,}), pruning...")
            # Keep only the best states
            open_heap.sort()
            open_heap = open_heap[:400000]
            heapq.heapify(open_heap)
         
        _, _, current = heapq.heappop(open_heap)
        
        curr_hash = current.hash
        
        # Skip if already exploreds
        if curr_hash in closed:
            continue
        
        closed.add(curr_hash)
        iterations += 1

        if iterations % 2000 == 0:
            heap_size = len(open_heap)
            mem_mb = (len(closed) * 200 + heap_size * 500) / 1024 / 1024  # Rough estimate
            print(f"[{iterations:,}] Heap: {heap_size:,} | Closed: {len(closed):,} | D:{current.depth} | S:{current.score} | ~{mem_mb:.1f}MB")
        
        if curr_hash == current.goal_hash:
            print("\n" + "="*60)
            print("✅ SOLUTION FOUND!")
            print("="*60)
            print(f"Iterations:      {iterations:,}")
            print(f"States explored: {len(closed):,}")
            print(f"Max heap size:   {max_heap_size:,}")
            print(f"Solution depth:  {current.depth}")
            print(f"Final score:     {current.score}")
            print("="*60)
            
            # Reconstruct and print the solution path
            print("\n" + "="*60)
            print("SOLUTION PATH (step by step):")
            print("="*60 + "\n")
            
            # Reconstruct path by tracing back through parent_map
            path_hashes = []
            node_hash = curr_hash
            
            while node_hash is not None:
                path_hashes.append(node_hash)
                node_hash = parent_map.get(node_hash)
            
            path_hashes.reverse()
            
            # Print each step
            for step_num, step_hash in enumerate(path_hashes):
                node = node_cache[step_hash]
                print(f"Step {step_num}:")
                node.print_data()
                print()
            
            print("="*60)
            print(f"Total steps to solution: {len(path_hashes) - 1}")
            print("="*60 + "\n")
            
            break
        
        # Generate successors on-the-fly
        for successor in current.generate_successors():
            succ_hash = successor.hash
            # Only add if not already explored AND not already in heap
            if succ_hash not in closed and succ_hash not in visited:
                visited.add(succ_hash)
                counter += 1
                parent_map[succ_hash] = curr_hash
                node_cache[succ_hash] = successor  # Store node for path reconstruction
                heapq.heappush(open_heap, (successor.score, counter, successor))
        
        
    file.close()
    

if __name__ == "__main__":
    main()