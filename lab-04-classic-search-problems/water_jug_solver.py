from collections import deque


def solve_water_jug(capacity_a, capacity_b, target):
    if capacity_a < 0 or capacity_b < 0 or target < 0:
        raise ValueError("Capacities and target must be non-negative.")

    if target > max(capacity_a, capacity_b):
        return None

    if target == 0:
        return [(0, 0)]

    start = (0, 0)
    queue = deque([start])
    parent = {start: None}

    while queue:
        a, b = queue.popleft()

        if a == target or b == target:
            path = []
            current = (a, b)

            while current is not None:
                path.append(current)
                current = parent[current]

            return path[::-1]

        pour_ab = min(a, capacity_b - b)
        pour_ba = min(b, capacity_a - a)

        next_states = [
            (capacity_a, b),
            (a, capacity_b),
            (0, b),
            (a, 0),
            (a - pour_ab, b + pour_ab),
            (a + pour_ba, b - pour_ba)
        ]

        for state in next_states:
            if state not in parent:
                parent[state] = (a, b)
                queue.append(state)

    return None


if __name__ == "__main__":
    jug_a, jug_b, goal = 4, 3, 2
    answer = solve_water_jug(jug_a, jug_b, goal)

    if answer is None:
        print("No solution for the supplied capacities and target.")
    else:
        print("States for", goal, "litres using jugs", jug_a, "L and", jug_b, "L:")
        for state in answer:
            print(state)
