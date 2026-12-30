from collections import deque


def safe(state):
    farmer, lion, goat, cabbage = state

    if lion == goat and farmer != goat:
        return False

    if goat == cabbage and farmer != goat:
        return False

    return True


def solve():
    start = (0, 0, 0, 0)
    goal = (1, 1, 1, 1)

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

        farmer, lion, goat, cabbage = state
        next_states = []

        next_states.append((1 - farmer, lion, goat, cabbage))

        if lion == farmer:
            next_states.append((1 - farmer, 1 - lion, goat, cabbage))

        if goat == farmer:
            next_states.append((1 - farmer, lion, 1 - goat, cabbage))

        if cabbage == farmer:
            next_states.append((1 - farmer, lion, goat, 1 - cabbage))

        for next_state in next_states:
            if safe(next_state) and next_state not in parent:
                parent[next_state] = state
                queue.append(next_state)

    return None


if __name__ == "__main__":
    solution = solve()
    names = ["Farmer", "Lion", "Goat", "Cabbage"]

    if solution is None:
        print("No solution found.")
    else:
        for step, state in enumerate(solution):
            left = [names[i] for i in range(4) if state[i] == 0]
            right = [names[i] for i in range(4) if state[i] == 1]

            print("Step", step)
            print("Left:", left)
            print("Right:", right)
            print()
