"""Dynamic Programming - Super Washing Machines"""
def find_min_moves(machines):
    total = sum(machines)
    n = len(machines)
    
    if total % n != 0:
        return -1
    
    target = total // n
    max_moves = 0
    running_sum = 0
    
    for machines_in_room in machines:
        running_sum += machines_in_room - target
        max_moves = max(max_moves, abs(running_sum), machines_in_room - target)
    
    return max_moves