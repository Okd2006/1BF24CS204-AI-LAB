from collections import deque

# Grid symbols:
# 'S' = start position
# 'D' = dirty cell
# '#' = wall (if needed)
# '.' = clean cell


def print_grid(board):
    for row in board:
        print(" ".join(row))
    print()


def find_all_dirty(board):
    dirty = []
    for r in range(len(board)):
        for c in range(len(board[0])):
            if board[r][c] == 'D':
                dirty.append((r, c))
    return dirty


def bfs_shortest_path(board, start, goal):
    rows = len(board)
    cols = len(board[0])
    q = deque([start])
    visited = {start}
    parent = {start: None}

    while q:
        r, c = q.popleft()

        if (r, c) == goal:
            break

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if board[nr][nc] != '#' and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    q.append((nr, nc))

    if goal not in parent and goal != start:
        return []

    path = []
    cur = goal
    while cur is not None:
        path.append(cur)
        cur = parent[cur]

    path.reverse()
    return path


def vacuum_clean(rows, cols):
    # Assume the full room is dirty initially.
    board = [['D' for _ in range(cols)] for _ in range(rows)]

    # Start position is at the top-left corner
    start = (0, 0)
    board[0][0] = 'S'

    print("Initial room:")
    print_grid(board)

    while True:
        dirty_cells = find_all_dirty(board)
        if not dirty_cells:
            print("Cleaning complete!")
            print_grid(board)
            break

        best_path = None
        best_goal = None

        # Pick the closest dirty cell using BFS
        for goal in dirty_cells:
            path = bfs_shortest_path(board, start, goal)
            if path and (best_path is None or len(path) < len(best_path)):
                best_path = path
                best_goal = goal

        if best_path is None:
            print("No reachable dirty cells.")
            print_grid(board)
            break

        # Move robot along the path to the dirty cell
        for r, c in best_path[1:]:
            board[start[0]][start[1]] = '.'
            start = (r, c)
            board[r][c] = 'S'
            print(f"Robot moved to: ({r}, {c})")
            print_grid(board)

        # Clean the current dirty cell
        goal_r, goal_c = best_goal
        board[goal_r][goal_c] = 'S'
        print(f"Cleaned cell: ({goal_r}, {goal_c})")
        print_grid(board)

        # Keep robot at the cleaned cell as start
        start = (goal_r, goal_c)


rows = int(input("Enter room rows: "))
cols = int(input("Enter room columns: "))

print(f"\nRoom dimensions: {rows} x {cols}")
vacuum_clean(rows, cols)
