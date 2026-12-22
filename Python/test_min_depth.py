import sys
sys.path.insert(0, '/home/vic/Documents/LeetCode/CC/Python')
from 20_binary_trees.minimum_depth import min_depth_bfs, min_depth_dfs_special, build_tree_from_list, tree_to_list

root = build_tree_from_list([3, 9, 20, None, None, 15, 7])
print(f'BFS: {min_depth_bfs(root)}')
print(f'DFS: {min_depth_dfs_special(root)}')