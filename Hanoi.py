def hanoi_solver(n: int) -> str:
    """
    Solves the Tower of Hanoi puzzle for n disks and returns a string
    containing every state of the rods after each move, separated by a newline.
    """
    # Initialize rods: rod 0 has all disks from n down to 1, rods 1 and 2 are empty
    rods = [list(range(n, 0, -1)), [], []]
    moves = []

    # Record the initial state
    def get_state_str() -> str:
        # Format lists without spaces inside elements like [3, 2, 1] [] []
        return f"{rods[0]} {rods[1]} {rods[2]}"

    moves.append(get_state_str())

    def move_disks(disk_count: int, source: int, target: int, auxiliary: int):
        if disk_count == 1:
            # Move the top disk from source to target
            disk = rods[source].pop()
            rods[target].append(disk)
            moves.append(get_state_str())
        else:
            # Step 1: Move n-1 disks from source to auxiliary
            move_disks(disk_count - 1, source, auxiliary, target)
            # Step 2: Move the nth disk from source to target
            disk = rods[source].pop()
            rods[target].append(disk)
            moves.append(get_state_str())
            # Step 3: Move n-1 disks from auxiliary to target
            move_disks(disk_count - 1, auxiliary, target, source)

    # Start the recursive algorithm (Rod 0 is source, Rod 2 is target, Rod 1 is auxiliary)
    if n > 0:
        move_disks(n, 0, 2, 1)

    return "\n".join(moves)