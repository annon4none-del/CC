"""
Recursion II - Tower of Hanoi (with recursion tree presentation)
Session 3, 2 hours

Problem: Tower of Hanoi is a mathematical puzzle where we have three rods and n disks.
The disks are stacked on rod 1 in decreasing size (largest at bottom, smallest on top).
The goal is to move all disks to rod 3 following these rules:
1. Only one disk can be moved at a time
2. A disk can only be moved if it is the uppermost disk on the stack
3. No larger disk may be placed on top of a smaller disk

Algorithm (Recursive):
- To move n disks from source to destination using auxiliary:
  1. Move n-1 disks from source to auxiliary (using destination as helper)
  2. Move the nth disk from source to destination
  3. Move n-1 disks from auxiliary to destination (using source as helper)

Base case: When n == 1, simply move the single disk from source to destination.

Time Complexity: O(2^n - 1) - minimum number of moves required
Space Complexity: O(n) - recursion stack depth

Recursion Tree:
For n=3, the recursion tree shows all the moves:
        move(3, A, C, B)
        /          |          \
     move(2, A, B, C)  move(1, A, C)  move(2, B, C, A)
     /      |          |          |          |      \
  move(1) move(1)    move(1)  move(1)  move(1) move(1) move(1) move(1)
  A->B   C->C   A->C  A->B   B->A   B->C   C->B   C->A

Each level halves the problem size until reaching base case n=1.
"""

def tower_of_hanoi(n, source='A', auxiliary='B', destination='C'):
    """
    Solve Tower of Hanoi problem recursively and print each move.
    
    Args:
        n (int): Number of disks
        source (str): Source rod label
        auxiliary (str): Auxiliary rod label
        destination (str): Destination rod label
        
    Returns:
        int: Total number of moves made
        
    Time Complexity: O(2^n - 1)
    Space Complexity: O(n) - recursion stack depth
    """
    move_count = [0]  # Use list to allow modification in nested function
    
    def move_disk(from_rod, to_rod):
        """Helper to record a move."""
        move_count[0] += 1
        print(f"Move disk from {from_rod} to {to_rod}")
    
    def _hanoi(n, src, aux, dst):
        """Recursive helper to solve Tower of Hanoi."""
        if n == 1:
            # Base case: move single disk from source to destination
            move_disk(src, dst)
        else:
            # Step 1: Move n-1 disks from source to auxiliary using destination as helper
            _hanoi(n - 1, src, dst, aux)
            
            # Step 2: Move the nth disk from source to destination
            move_disk(src, dst)
            
            # Step 3: Move n-1 disks from auxiliary to destination using source as helper
            _hanoi(n - 1, aux, src, dst)
    
    if n > 0:
        _hanoi(n, source, auxiliary, destination)
    
    return move_count[0]


def tower_of_hanoi_moves(n, source='A', auxiliary='B', destination='C'):
    """
    Generate Tower of Hanoi moves as a list without printing.
    
    Args:
        n (int): Number of disks
        source (str): Source rod label
        auxiliary (str): Auxiliary rod label
        destination (str): Destination rod label
        
    Returns:
        list: List of (from_rod, to_rod) tuples
        
    Time Complexity: O(2^n - 1)
    Space Complexity: O(n) - recursion stack
    """
    moves = []
    
    def _hanoi(n, src, aux, dst):
        if n == 1:
            moves.append((src, dst))
        else:
            _hanoi(n - 1, src, dst, aux)
            moves.append((src, dst))
            _hanoi(n - 1, aux, src, dst)
    
    if n > 0:
        _hanoi(n, source, auxiliary, destination)
    
    return moves


def print_recursion_tree(n, source='A', auxiliary='B', destination='C', indent=0):
    """
    Print the recursion tree for Tower of Hanoi.
    
    Args:
        n (int): Number of disks
        source (str): Source rod
        auxiliary (str): Auxiliary rod
        destination (str): Destination rod
        indent (int): Current indentation level for tree visualization
    """
    if n == 0:
        return
    
    # Print current node
    prefix = "  " * indent
    print(f"{prefix}move({n}, {source}, {auxiliary}, {destination})")
    
    # Print children in the recursion tree
    if n > 1:
        print(f"{prefix}  |          |          |")
        print(f"{prefix}  V          V          V")
        # Child 1: move(n-1, source, destination, auxiliary)
        print_recursion_tree(n - 1, source, destination, auxiliary, indent + 2)
        # Child 2: move(1, source, auxiliary, destination) - the base case
        print(f"{prefix}  |          |          |")
        print(f"{prefix}  V          V          V")
        # Child 3: move(n-1, auxiliary, source, destination)
        print_recursion_tree(n - 1, auxiliary, source, destination, indent + 2)


if __name__ == "__main__":
    print("=== Tower of Hanoi Solution for n=3 ===\n")
    n = 3
    total_moves = tower_of_hanoi(n)
    print(f"\nTotal moves: {total_moves}")
    print(f"(Expected: 2^{n} - 1 = {2**n - 1})\n")
    
    print("=== Recursion Tree Visualization ===\n")
    print_recursion_tree(n)
    
    print("\n=== Moves List (n=3) ===\n")
    moves = tower_of_hanoi_moves(n)
    for i, (from_rod, to_rod) in enumerate(moves, 1):
        print(f"{i}. Move from {from_rod} to {to_rod}")
    
    # Verify with n=4
    print("\n\n=== For n=4 ===")
    n = 4
    total_moves = tower_of_hanoi(n)
    print(f"Total moves: {total_moves} (Expected: {2**n - 1})")
    print(f"\nFirst 5 moves:")
    moves = tower_of_hanoi_moves(n)
    for i, (from_rod, to_rod) in enumerate(moves[:5], 1):
        print(f"{i}. Move from {from_rod} to {to_rod}")
