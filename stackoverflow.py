stackoverflow
def big_stack_overflow(n):
    print(f"Recursion depth: {n}")
    # No base case: recursive call keeps increasing depth indefinitely
    return big_stack_overflow(n + 1)

big_stack_overflow(1)
