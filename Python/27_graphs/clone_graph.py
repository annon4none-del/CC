"""Graphs - Clone Graph"""
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

def clone_graph(node):
    if not node:
        return None
    
    visited = {}
    
    def dfs(n):
        if n in visited:
            return visited[n]
        
        new_node = Node(n.val)
        visited[n] = new_node
        
        for neighbor in n.neighbors:
            new_node.neighbors.append(dfs(neighbor))
        
        return new_node
    
    return dfs(node)