# Task 10.1

def sequence_generator(func, first,n):
    current = first
    for _ in range(n):
        yield current
        current = func(current)

