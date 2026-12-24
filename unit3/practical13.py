blocks = ['A', 'B', 'C']

on = {
    'A': 'B',
    'B': None,
    'C': None
}

on_table = ['B', 'C']

def check_state():

    for block in blocks:

        if on[block] is not None:
            print(block, "is on", on[block])

        elif block in on_table:
            print(block, "is on table")

    print("\nClear Blocks:")

    occupied = set(on.values())

    for block in blocks:
        if block not in occupied:
            print(block)

check_state()
