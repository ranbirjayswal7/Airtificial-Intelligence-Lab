from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)


def is_valid_board(board):
    return len(board) == 9 and set(board) == set(range(9))


def is_solvable(board):
    values = [value for value in board if value != 0]
    inversions = 0

    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] > values[j]:
                inversions += 1

    return inversions % 2 == 0


def neighbors(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)

    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = row + dr, col + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            other = nr * 3 + nc
            next_board = list(state)
            next_board[blank], next_board[other] = next_board[other], next_board[blank]
            yield tuple(next_board)


def solve(start):
    if not is_valid_board(start):
        raise ValueError("Board must contain each number from 0 to 8 exactly once.")

    if not is_solvable(start):
        return None

    queue = deque([start])
    parent = {start: None}

    while queue:
        current = queue.popleft()

        if current == GOAL:
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            return path[::-1]

        for next_state in neighbors(current):
            if next_state not in parent:
                parent[next_state] = current
                queue.append(next_state)

    return None


def display(state):
    for row in range(0, 9, 3):
        print(" ".join("_" if value == 0 else str(value)
                       for value in state[row:row + 3]))
    print()


if __name__ == "__main__":
    initial = (1, 2, 3, 4, 0, 6, 7, 5, 8)
    solution = solve(initial)

    if solution is None:
        print("This board has no solution.")
    else:
        print("Solution found in", len(solution) - 1, "moves:")
        for board in solution:
            display(board)
