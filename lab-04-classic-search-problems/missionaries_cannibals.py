from collections import deque

MOVES = ((1, 0), (2, 0), (0, 1), (0, 2), (1, 1))


def safe_state(m, c):
    if not (0 <= m <= 3 and 0 <= c <= 3):
        return False

    right_m = 3 - m
    right_c = 3 - c

    return (m == 0 or m >= c) and (right_m == 0 or right_m >= right_c)


def solve():
    start = (3, 3, 0)
    goal = (0, 0, 1)
    queue = deque([start])
    parent = {start: None}

    while queue:
        state = queue.popleft()

        if state == goal:
            path = []
            current = state

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        m, c, boat = state

        for move_m, move_c in MOVES:
            if boat == 0:
                next_state = (m - move_m, c - move_c, 1)
            else:
                next_state = (m + move_m, c + move_c, 0)

            nm, nc, side = next_state

            if (1 <= move_m + move_c <= 2 and safe_state(nm, nc)
                    and next_state not in parent):
                parent[next_state] = state
                queue.append(next_state)

    return None


if __name__ == "__main__":
    solution = solve()

    if solution is None:
        print("No solution found.")
    else:
        print("State: (missionaries-left, cannibals-left, boat-side)")
        for step, state in enumerate(solution):
            side = "Left" if state[2] == 0 else "Right"
            print(step, ":", state, "| boat:", side)

        print("Crossings:", len(solution) - 1)
