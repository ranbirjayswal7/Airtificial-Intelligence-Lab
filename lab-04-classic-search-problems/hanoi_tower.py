def solve_hanoi(disks, source="A", auxiliary="B", destination="C"):
    if disks < 0:
        raise ValueError("The number of disks cannot be negative.")

    moves = []

    def move_stack(n, start, spare, end):
        if n == 0:
            return

        move_stack(n - 1, start, end, spare)
        moves.append((start, end))
        move_stack(n - 1, spare, start, end)

    move_stack(disks, source, auxiliary, destination)
    return moves


if __name__ == "__main__":
    count = 3
    solution = solve_hanoi(count)

    for number, move in enumerate(solution, start=1):
        print("Move", number, ":", move[0], "->", move[1])

    print("Total moves:", len(solution), "(expected:", 2 ** count - 1, ")")
